"""
Guard against drift between the pydantic models and the E-Link 2 record schema.

The schema is vendored at tests/data/record-schema.json; refresh it with
``uv run python scripts/fetch_record_schema.py``. When upstream adds or removes
fields or enum values, these tests fail with the exact names to fix.

Rules enforced, per model and enum:

* every schema property is modeled;
* a model field the schema does not define must be marked deprecated
  (``Field(deprecated=...)``) until it is removed;
* every schema enum value is accepted;
* a package enum value the schema does not define must be marked deprecated,
  unless it is listed in KNOWN_EXTRA_VALUES with a reason;
* every string ``maxLength`` in the schema (including on array items) is
  enforced at the same limit or a stricter one;
* every schema field restricted to an enum is restricted in the model too.

``maxLength`` on an *array* is not a valid JSON Schema keyword and is ignored.
"""

import json
from pathlib import Path

import pytest

from elinkapi.affiliation import Affiliation
from elinkapi.auditlogs import AuditLog
from elinkapi.contribution import Contribution
from elinkapi.geolocation import Geolocation, GeolocationType, Point
from elinkapi.identifier import Identifier, IdentifierType
from elinkapi.media_file import MediaFile, UrlType
from elinkapi.media_info import MediaInfo
from elinkapi.organization import (
    Organization,
    OrganizationIdentifier,
    OrganizationIdentifierType,
    OrganizationType,
)
from elinkapi.person import Person, PersonType
from elinkapi.record import (
    AccessLimitation,
    CollectionType,
    DatasetType,
    ProductType,
    RecordResponse,
    SensitivityFlag,
    WorkflowStatus,
)
from elinkapi.related_identifier import (
    RelatedIdentifier,
    RelatedIdentifierRelation,
    RelatedIdentifierType,
)
from elinkapi.revision import Revision
from elinkapi.revision_comparison import RevisionComparison

SCHEMA = json.loads((Path(__file__).parent / "data" / "record-schema.json").read_text())
DEFS = SCHEMA["definitions"]


def _props(definition: dict) -> dict:
    return definition.get("properties", {})


# (model, schema properties it must mirror)
MODELS = [
    # RecordResponse carries every Record field plus the read-only ones; the
    # revision endpoints also populate the Revision definition's validity dates.
    (RecordResponse, {**SCHEMA["properties"], **_props(DEFS["Revision"])}),
    (Person, _props(DEFS["Person"])),
    (Affiliation, DEFS["Person"]["properties"]["affiliations"]["items"]["properties"]),
    (Organization, _props(DEFS["Organization"])),
    (OrganizationIdentifier, _props(DEFS["OrganizationIdentifier"])),
    (Identifier, _props(DEFS["Identifier"])),
    (RelatedIdentifier, _props(DEFS["RelatedIdentifier"])),
    (Geolocation, _props(DEFS["Geolocation"])),
    (Point, DEFS["Geolocation"]["properties"]["points"]["items"]["properties"]),
    (MediaInfo, _props(DEFS["MediaSet"])),
    (MediaFile, _props(DEFS["MediaFile"])),
    (AuditLog, _props(DEFS["AuditLog"])),
    (Revision, _props(DEFS["VersionSummary"])),
    (RevisionComparison, _props(DEFS["ValueDifference"])),
]

# (package enum, schema enum values)
ENUMS = [
    (AccessLimitation, SCHEMA["properties"]["access_limitations"]["items"]["enum"]),
    (WorkflowStatus, SCHEMA["properties"]["workflow_status"]["enum"]),
    (CollectionType, SCHEMA["properties"]["collection_type"]["enum"]),
    (SensitivityFlag, SCHEMA["properties"]["sensitivity_flag"]["enum"]),
    (DatasetType, SCHEMA["properties"]["dataset_type"]["enum"]),
    (ProductType, DEFS["ProductType"]["enum"]),
    (PersonType, DEFS["PersonType"]["enum"]),
    (OrganizationType, DEFS["OrganizationType"]["enum"]),
    (OrganizationIdentifierType, DEFS["OrganizationIdentifierType"]["enum"]),
    (IdentifierType, DEFS["IdentifierType"]["enum"]),
    (Contribution, DEFS["ContributorType"]["enum"]),
    (RelatedIdentifierType, DEFS["RelatedIdentifier"]["properties"]["type"]["enum"]),
    (RelatedIdentifierRelation, DEFS["RelationType"]["enum"]),
    (GeolocationType, DEFS["Geolocation"]["properties"]["type"]["enum"]),
    (UrlType, DEFS["MediaFile"]["properties"]["url_type"]["enum"]),
]


# Values the package accepts on purpose although the published schema does not
# list them yet. Keep this short, and say why each one is here.
KNOWN_EXTRA_VALUES = {
    IdentifierType: {"SCL"},  # added in 0.5.5; the schema enum lags the API
}


def _ids(pairs):
    return [p[0].__name__ for p in pairs]


# --- helpers over JSON schemas -------------------------------------------------


def _resolve(node: dict, defs: dict) -> dict:
    """Follow a local $ref (schema "#/definitions/X" or pydantic "#/$defs/X")."""
    while isinstance(node, dict) and "$ref" in node:
        node = defs[node["$ref"].rsplit("/", 1)[-1]]
    return node


def _branches(node: dict, defs: dict):
    """Yield the node and every anyOf/oneOf/allOf branch, refs resolved."""
    node = _resolve(node, defs)
    yield node
    for key in ("anyOf", "oneOf", "allOf"):
        for sub in node.get(key, []):
            yield from _branches(sub, defs)


def _string_max_length(node: dict, defs: dict, *, items: bool) -> int | None:
    """
    The maxLength on a string field (items=False) or on the string items of
    an array field (items=True); None when unconstrained.
    """
    limits = []
    for branch in _branches(node, defs):
        if items:
            if branch.get("type") == "array" and "items" in branch:
                limits += [
                    b["maxLength"]
                    for b in _branches(branch["items"], defs)
                    if "maxLength" in b
                ]
        elif branch.get("type") != "array" and "maxLength" in branch:
            limits.append(branch["maxLength"])
    return min(limits) if limits else None


def _allowed_values(node: dict, defs: dict) -> set | None:
    """Values a field (or its array items) is restricted to; None if open."""
    values: set = set()
    found = False
    for branch in _branches(node, defs):
        if branch.get("type") == "array" and "items" in branch:
            inner = _allowed_values(branch["items"], defs)
            if inner is not None:
                values |= inner
                found = True
        if "enum" in branch:
            values |= {v for v in branch["enum"] if v is not None}
            found = True
        if "const" in branch:
            values.add(branch["const"])
            found = True
    return values if found else None


def _model_schema(model) -> tuple[dict, dict]:
    js = model.model_json_schema()
    return js["properties"], js.get("$defs", {})


# --- field set -----------------------------------------------------------------


@pytest.mark.parametrize("model,props", MODELS, ids=_ids(MODELS))
def test_every_schema_property_is_modeled(model, props):
    missing = sorted(set(props) - set(model.model_fields))
    assert not missing, f"{model.__name__} is missing schema fields: {missing}"


@pytest.mark.parametrize("model,props", MODELS, ids=_ids(MODELS))
def test_fields_not_in_schema_are_deprecated(model, props):
    extras = set(model.model_fields) - set(props)
    undeprecated = sorted(f for f in extras if not model.model_fields[f].deprecated)
    assert not undeprecated, (
        f"{model.__name__} has fields that are not in the record schema; "
        f"remove them or mark them deprecated: {undeprecated}"
    )


# --- enums ---------------------------------------------------------------------


@pytest.mark.parametrize("enum,values", ENUMS, ids=_ids(ENUMS))
def test_every_schema_enum_value_is_accepted(enum, values):
    missing = sorted(set(values) - {m.value for m in enum})
    assert not missing, f"{enum.__name__} is missing schema values: {missing}"


@pytest.mark.parametrize("enum,values", ENUMS, ids=_ids(ENUMS))
def test_enum_values_not_in_schema_are_deprecated(enum, values):
    undeprecated = sorted(
        m.value
        for m in enum
        if m.value not in values
        and not getattr(m, "deprecated", False)
        and m.value not in KNOWN_EXTRA_VALUES.get(enum, set())
    )
    assert not undeprecated, (
        f"{enum.__name__} has values that are not in the record schema; "
        f"remove them or mark them deprecated: {undeprecated}"
    )


# --- constraints ---------------------------------------------------------------


@pytest.mark.parametrize("model,props", MODELS, ids=_ids(MODELS))
@pytest.mark.parametrize("items", [False, True], ids=["field", "items"])
def test_schema_max_lengths_are_enforced(model, props, items):
    model_props, model_defs = _model_schema(model)
    problems = []
    for name, spec in props.items():
        limit = _string_max_length(spec, DEFS, items=items)
        if limit is None or name not in model_props:
            continue
        enforced = _string_max_length(model_props[name], model_defs, items=items)
        if enforced is None:
            # an enum restriction satisfies the limit if every value fits
            allowed = _allowed_values(model_props[name], model_defs)
            if allowed and max(len(str(v)) for v in allowed) <= limit:
                continue
        if enforced is None or enforced > limit:
            problems.append(f"{name}: schema {limit}, model {enforced}")
    assert not problems, f"{model.__name__} max lengths: {problems}"


@pytest.mark.parametrize("model,props", MODELS, ids=_ids(MODELS))
def test_schema_enum_fields_are_restricted(model, props):
    model_props, model_defs = _model_schema(model)
    problems = []
    for name, spec in props.items():
        expected = _allowed_values(spec, DEFS)
        if expected is None or name not in model_props:
            continue
        actual = _allowed_values(model_props[name], model_defs)
        if actual is None:
            problems.append(f"{name}: unrestricted")
        elif not expected <= actual:
            problems.append(f"{name}: missing {sorted(expected - actual)}")
    assert not problems, f"{model.__name__} enum fields: {problems}"
