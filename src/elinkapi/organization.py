from typing import Any

from pydantic import Field, field_validator, model_validator

from .contribution import Contribution
from .identifier import Identifier
from .utils import DocStrEnum, ElinkModel, Validation


class OrganizationType(DocStrEnum):
    """
    Defines the TYPE of this Organization.
    """

    AUTHOR = "AUTHOR"
    CONTRIBUTING = "CONTRIBUTING"
    RESEARCHING = "RESEARCHING"
    SPONSOR = "SPONSOR"
    PAMS_TD_INST = "PAMS_TD_INST", "Not in the E-Link 2 record schema", True


class Organization(BaseModel):
    """
    Represents an Organzation related to the associated record or product.  The "type" indicates the association of the organization
    to the metadata; one of AUTHOR, CONTRIBUTING, RESEARCHING, SPONSOR, etc. as defined in Organization.Type enumeration, and a "name"
    and/or "ror_id" value for this Organization.

    CONTRIBUTING Organizations should additionally supply a contributor_type value, as indicated by the contribution.Contribution
    enumeration values.  Additionally SPONSOR Organizations may have one or more Identifier values associated, usually one or more contract
    numbers (DOE or non-DOE).  See Identifier class for details on these values.  Only SPONSOR Organizations may have these values.
    """

    model_config = ConfigDict(validate_assignment=True)

    type: OrganizationType
    name: str | None = None
    contributor_type: Contribution | None = None
    identifiers: list[Identifier] = Field(default_factory=list)
    ror_id: str | None = Field(default=None, pattern=Validation.ROR_ID_PATTERN)

    @model_validator(mode="after")
    def name_or_ror(self):
        if not self.name and not self.ror_id:
            raise ValueError("Either name and/or ROR ID value is required.")
        return self

    def add(self, item: Identifier):
        """
        Add an identifier to this Organization.
        """
        if self.type is not None and self.type != OrganizationType.SPONSOR:
            raise ValueError("Only sponsoring organizations may specify identifiers.")

        if item.type not in [
            IdentifierType.AWARD_DOI,
            IdentifierType.CONTRACT_NUMBER,
            IdentifierType.DOE_CONTRACT_NUMBER,
        ]:
            raise ValueError("Identifier type not allowed as Organization identifier.")

        self.identifiers.append(item)
