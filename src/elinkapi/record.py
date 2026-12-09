from datetime import date, datetime
from enum import Enum
from typing import Annotated

from pydantic import Field, StringConstraints, field_validator

from .access_limitation import AccessLimitation
from .auditlogs import AuditLog
from .geolocation import Geolocation
from .identifier import Identifier
from .media_info import MediaInfo
from .organization import Organization
from .person import Person
from .related_identifier import RelatedIdentifier
from .utils import DocStrEnum, ElinkModel, ElinkResponseModel


class JournalType(str, Enum):
    """ "
    Describes the particular type of this journal publication, and is only applicable to
    ProductType JA.
    """

    Manuscript = "FT"
    DOEAcceptedManuscript = "AM"
    DOEAcceptedManuscriptNoDOI = "AW"
    PublishedArticle = "PA"
    PublishedAcceptedManuscript = "PM"


class PAMSPublicationStatus(str, Enum):
    """Deprecated: PAMS fields are not in the E-Link 2 record schema; removed in 0.7.0."""

    Published = "PUBLISHED"
    Other = "OTHER"
    Submitted = "SUBMITTED"
    UnderReview = "UNDER_REVIEW"
    Accepted = "ACCEPTED"
    AwaitingPublication = "AWAITING_PUBLICATION"
    Pending = "PENDING"
    Granted = "GRANTED"
    Licensed = "LICENSED"
    NONE = "NONE"


class PAMSPatentStatus(str, Enum):
    """Deprecated: PAMS fields are not in the E-Link 2 record schema; removed in 0.7.0."""

    Submitted = 1
    Pending = 2
    Granted = 3


class PAMSProductSubType(str, Enum):
    """Deprecated: PAMS fields are not in the E-Link 2 record schema; removed in 0.7.0."""

    JournalArticle = 1
    Book = 2
    BookChapter = 3
    ThesisDissertation = 4
    ConferencePaper = 5
    Website = 6
    OtherPublication = 7
    Patent = 8
    Invention = 9
    License = 10
    AudioVideo = 11
    Databases = 12
    DataResearchMaterial = 13
    EducationAidsCurricula = 14
    EvaluationInstruments = 15
    InstrumentsEquipment = 16
    Models = 17
    PhysicalCollections = 18
    Protocols = 19
    SoftwareNetWare = 20
    SurveyInstruments = 21
    OtherAwardProduct = 22
    TechnologyTechnique = 23


class ProductType(DocStrEnum):
    """
    Indicates the type of product represented by this record.  Each product type may require or disallow certain fields; for example,
    JA requires a number of "journal-related" fields, while most other types disallow information in these fields.
    """

    AccomplishmentReport = "AR", "Accomplishment Report"
    Book = "B", "Book"
    Conference = "CO", "Conference"
    Dataset = "DA", "Dataset"
    FactSheet = "FS", "Fact Sheet"
    JournalArticle = "JA", "Journal Article"
    Miscellaneous = "MI", "Miscellaneous"
    Other = "OT", "Other"
    Patent = "P", "Patent"
    ProgramDocument = "PD", "Program Document"
    SoftwareManual = "SM", "Software Manual"
    ThesisDissertation = "TD", "Thesis/Dissertation"
    TechnicalReport = "TR", "Technical Report"
    PatentApplication = "PA", "Patent Application"
    Audiovisual = "AV", "Audiovisual; not in the E-Link 2 record schema", True


class WorkflowStatus(DocStrEnum):
    """
    Current processing state of a given revision/record.  Users generally submit in Saved ("SA"), SubmitReleasing ("SR"), or SubmitOSTI ("SO");
    for the latter state, automated workflow processes will move through the other states ultimately to Released ("R").  Revisions will
    remain in Validated ("SV") state until for example media is attached and processed if applicable.  Failure states, such as FailedValidation ("SF")
    and FailedRelease ("SX") should have explanations in the revision audit log information.
    """

    Saved = "SA", "Saved, in a holding state, not to be processed"
    SubmitReleasing = (
        "SR",
        "Submit to Releasing Official, additional required validations, must be approved to release",
    )
    SubmitOSTI = (
        "SO",
        "Submit to OSTI, releasing official approval level. At this level, record processing and release begins",
    )
    Released = "R", "Released, record has been successfully processed"
    Validated = "SV", "Submitted and validated; pending release"
    FailedValidation = "SF", "Submitted but failed validation"
    FailedRelease = "SX", "Submitted but failed to release"


class SensitivityFlag(DocStrEnum):
    """
    Sensitivity of the most recently released revision of a record, calculated
    and maintained by E-Link for released records only (read-only).
    """

    U = "U", "Unlimited distribution"
    S = "S", "Sensitive, no public distribution"
    H = "H", "Hybrid sensitivity"
    X = "X", "No distribution, usually error condition"


class DatasetType(DocStrEnum):
    """Qualifies a dataset (product type DA) submission."""

    Instrument = "Instrument", "Instrument-based data"


_NOT_IN_SCHEMA = "Not in the E-Link 2 record schema; removed in 0.7.0"

# date-typed Record fields that accept the parse_date string formats
_DATE_FIELDS = (
    "contract_award_date",
    "media_embargo_sunset_date",
    "opn_declassified_date",
    "patent_file_date",
    "patent_priority_date",
    "prot_release_date",
    "publication_date",
    "released_to_osti_date",
    "report_period_end_date",
    "report_period_start_date",
    "sbiz_release_date",
)


class Record(ElinkModel):
    """
    Describes a particular record or product (e.g., dataset, technical report, journal article, etc.) with all
    associated bibliographic metadata information.

    Each record has a unique identifier in osti_id; for new records, this will be returned upon successful submission.
    Subsequent revisions to the record should supply this value to uniquely identify the record.  Many fields may also detail
    various administrative fields (various dates and workflow states during processing).

    Record construction will default certain fields, as well as indicate which are required at a mimimum (in this case,
    product_type and title are required.)  The following are one-to-many child components and classes of their own:

    - persons (Person)
    - organizations (Organization)
    - geolocations (Geolocation)
    - identifiers (Identifier)
    - related_identifiers (RelatedIdentifier)
    """

    osti_id: int | None = None
    workflow_status: WorkflowStatus | None = None
    access_limitations: list[AccessLimitation] | None = Field(default_factory=list)
    access_limitation_other: str | None = Field(default=None, max_length=1_000)
    announcement_codes: list[str] = Field(default_factory=list)
    availability: str | None = None
    edition: str | None = Field(default=None, max_length=10)
    volume: str | None = Field(default=None, max_length=68)
    conference_information: str | None = None
    conference_type: str | None = Field(default=None, max_length=1)
    conference_title: str | None = Field(default=None, max_length=2_000)
    conference_location: str | None = Field(default=None, max_length=2_000)
    conference_date: str | None = Field(default=None, max_length=200)
    contract_award_date: date | None = None
    country_publication_code: str | None = Field(default="US", max_length=5)
    cui_basic_categories: list[str] = Field(default_factory=list)
    cui_specified_categories: list[str] = Field(default_factory=list)
    cui_limited_dissemination_controls: list[str] = Field(default_factory=list)
    cui_rel_to: str | None = None
    cui_display_only: str | None = None
    dataset_type: DatasetType | None = None
    dataset_content: str | None = Field(default=None, max_length=2_000)
    descriptors: list[str] = Field(default_factory=list)
    doe_funded_flag: str | None = Field(default=None, max_length=1)
    doi: str | None = None
    doi_infix: str | None = None
    edit_reason: str | None = None
    geolocations: list[Geolocation] = Field(default_factory=list)
    format_information: str | None = None
    issue: str | None = Field(default=None, max_length=80)
    journal_license_url: str | None = Field(default=None, max_length=255)
    journal_name: str | None = Field(default=None, max_length=250)
    journal_open_access_flag: str | None = Field(default=None, max_length=1)
    journal_type: str | None = Field(default=None, max_length=2)
    keywords: list[str] = Field(default_factory=list)
    languages: list[str] = Field(default=["English"])
    media_embargo_sunset_date: date | None = None
    opn_addressee: str | None = None
    opn_declassified_date: date | None = None
    opn_declassified_status: str | None = None
    opn_document_categories: list[str] = Field(default_factory=list)
    opn_document_location: str | None = None
    opn_fieldoffice_acronym_code: str | None = Field(default=None, max_length=10)
    other_information: list[str] = Field(default_factory=list)
    ouo_release_date: datetime | None = None
    paper_flag: bool | None = None
    patent_assignee: str | None = None
    patent_file_date: date | None = None
    patent_priority_date: date | None = None
    pdouo_exemption_number: str | None = None
    product_size: str | None = Field(default=None, max_length=50)
    product_type: ProductType
    product_type_other: str | None = Field(default=None, max_length=200)
    prot_flag: str | None = Field(default=None, max_length=5)
    prot_data_other: str | None = Field(default=None, max_length=80)
    prot_release_date: date | None = None
    publication_date: date | None = None
    publication_date_text: str | None = None
    publisher_information: str | None = Field(default=None, max_length=400)
    related_doc_info: str | None = Field(default=None, max_length=2_255)
    released_to_osti_date: date | None = None
    releasing_official_comments: str | None = None
    report_period_end_date: date | None = None
    report_period_start_date: date | None = None
    report_types: list[str] = Field(default_factory=list)
    report_type_other: str | None = Field(default=None, max_length=80)
    sbiz_flag: str | None = Field(default=None, max_length=6)
    sbiz_phase: str | None = Field(default=None, max_length=3)
    sbiz_previous_contract_number: str | None = Field(default=None, max_length=14)
    sbiz_release_date: date | None = None
    site_ownership_code: str | None = Field(default=None, max_length=10)
    site_unique_id: str | None = Field(default=None, max_length=36)
    subject_category_code: list[Annotated[str, StringConstraints(max_length=2)]] = Field(
        default_factory=list
    )
    subject_category_code_legacy: list[str] = Field(default_factory=list)
    title: str
    description: str | None = None
    identifiers: list[Identifier] = Field(default_factory=list)
    persons: list[Person] = Field(default_factory=list)
    organizations: list[Organization] = Field(default_factory=list)
    related_identifiers: list[RelatedIdentifier] = Field(default_factory=list)
    site_url: str | None = None

    # deprecated: not in the E-Link 2 record schema
    doe_supported_flag: bool | None = Field(default=None, deprecated=_NOT_IN_SCHEMA)
    invention_disclosure_flag: bool | None = Field(default=None, deprecated=_NOT_IN_SCHEMA)
    monographic_title: str | None = Field(default=None, deprecated=_NOT_IN_SCHEMA)
    pams_publication_status: str | None = Field(default=None, deprecated=_NOT_IN_SCHEMA)
    pams_publication_status_other: str | None = Field(default=None, deprecated=_NOT_IN_SCHEMA)
    pams_authors: str | None = Field(default=None, deprecated=_NOT_IN_SCHEMA)
    pams_editors: str | None = Field(default=None, deprecated=_NOT_IN_SCHEMA)
    pams_product_sub_type: int | None = Field(default=None, deprecated=_NOT_IN_SCHEMA)
    pams_patent_country_code: str | None = Field(default=None, deprecated=_NOT_IN_SCHEMA)
    pams_transnational_patent_office: str | None = Field(default=None, deprecated=_NOT_IN_SCHEMA)
    peer_reviewed_flag: bool | None = Field(default=None, deprecated=_NOT_IN_SCHEMA)

    @field_validator(*_DATE_FIELDS, mode="before")
    @classmethod
    def parse_date(cls, value) -> date | None:
        """
        Define several acceptable date-string formats to parse.
        """
        format_strings = ["%m/%d/%Y", "%m/%d/%y", "%Y-%m-%d"]

        # if already a date (or explicitly unset), we're done here
        if isinstance(value, datetime):
            return value.date()
        if value is None or isinstance(value, date):
            return value

        # attempt each format to attempt parsing dates
        for format in format_strings:
            try:
                return datetime.strptime(value, format).date()
            except ValueError:
                # skip validation errors
                pass

        # wasn't able to parse
        raise ValueError(f"Cannot parse {value} as a date.")

    @field_validator("access_limitations", mode="after")
    @classmethod
    def validate_access_limitations_combinations(
        cls, value: list[AccessLimitation] | None
    ) -> list[AccessLimitation] | None:
        if not value:
            return value

        requires_ouo = {
            AccessLimitation.ECI,
            AccessLimitation.PROT,
            AccessLimitation.PAT,
            AccessLimitation.LRD,
            AccessLimitation.PDOUO,
        }
        if requires_ouo.intersection(value) and AccessLimitation.OUO not in value:
            raise ValueError(
                "ECI, PROT, PAT, LRD, and PDOUO require OUO to be additionally specified."
            )

        if AccessLimitation.CUI in value and len(value) > 1:
            raise ValueError("CUI must be specified alone")
        return value

    def add(self, item):
        """
        Add an Identifier, Person, Organization, Geolocation, or RelatedIdentifier to this Record.
        """
        if isinstance(item, Identifier):
            self.identifiers.append(item)
        elif isinstance(item, Person):
            self.persons.append(item)
        elif isinstance(item, Organization):
            self.organizations.append(item)
        elif isinstance(item, RelatedIdentifier):
            self.related_identifiers.append(item)
        elif isinstance(item, Geolocation):
            self.geolocations.append(item)
        else:
            raise ValueError("Unable to determine type to add.")

    # def pretty_print_record(self):
    #     """Quick and dirty way to look at Record values - Does not show "None" value fields"""
    #     print("Record:")
    #     print(json.dumps(self.model_dump(exclude_none=True), indent=4, default=str))


class CollectionType(DocStrEnum):
    CHORUS = ("CHORUS", "CHORUS Sourced Journal Articles")
    DOE_GRANT = ("DOE_GRANT", "DOE Grantee or Financial Award Recipient submission")
    DOE_LAB = ("DOE_LAB", "DOE Laboratory submission")


class RecordResponse(ElinkResponseModel, Record):
    """
    Define the parameters of a Record as a response from either query or post/put requests, as
    returned by the API.  Includes certain read-only values set administratively by the API.

    Parsing a response never emits deprecation warnings, since older records may
    legitimately carry legacy values.
    """

    revision: int | None = None
    added_by: int | None = None
    added_by_email: str | None = None
    added_by_name: str | None = None
    added_by_pams_user_id: str | None = None
    edited_by: int | None = None
    edited_by_email: str | None = None
    edited_by_name: str | None = None
    edited_by_pams_user_id: str | None = None
    edit_source: str | None = None
    source_input_type: str | None = None
    source_edit_type: str | None = None
    collection_type: CollectionType | None = None
    record_category: int | None = None
    date_metadata_added: datetime | None = None
    date_metadata_updated: datetime | None = None
    date_submitted_to_osti_first: datetime | None = None
    date_submitted_to_osti_last: datetime | None = None
    date_released_first: datetime | None = None
    date_released_last: datetime | None = None
    # populated by the revision endpoints (schema "Revision" definition)
    date_valid_start: datetime | None = None
    date_valid_end: datetime | None = None
    sensitivity_flag: SensitivityFlag | None = None
    media: list[MediaInfo] = Field(default_factory=list)
    audit_logs: list[AuditLog] = Field(default_factory=list)

    # deprecated: not in the E-Link 2 record schema
    hidden_flag: bool | None = Field(default=False, deprecated=_NOT_IN_SCHEMA)
