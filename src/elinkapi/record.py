from datetime import date, datetime
from enum import Enum
from typing import Annotated

from pydantic import AfterValidator, BaseModel, ConfigDict, Field, field_validator

from .auditlogs import AuditLog
from .geolocation import Geolocation
from .identifier import Identifier
from .media_info import MediaInfo
from .organization import Organization
from .person import Person
from .related_identifier import RelatedIdentifier


class AccessLimitation(str, Enum):
    """
    Access limitations, or distribution limitations, describe the intended audience
    or any restrictions to be placed upon the distribution of this product's metadata
    and/or related full text.  This may range from UNL (Unlimited), being essentially
    no restriction, to various levels of limited audience notations as desired.

    Note that many combinations are disallowed as conflicting; UNL may not be
    combined with most others, for example, while OUO is often combined with various
    other levels (e.g., PROT, SSI, etc.)

    Some values are intended for legacy or historical records only, as indicated in
    the descriptions (AT, ILLIM, etc.)
    """

    AT = "Applied Technology (legacy)"
    UNL = "Unlimited"
    OPN = "Opennet"
    CPY = "Copyright"
    CUI = "Controlled Unclassified Information"
    OUO = "Official Use Only"
    ECI = "Export-controlled Information"
    SSI = "Security sensitive information"
    PROT = "Protected data"
    PAT = "Patented information"
    LRD = "Limited Rights Data"
    PDOUO = "Program-determined OUO"
    NNPI = "Naval Navication Propulsion Information"
    INTL = "International Data"
    ILLIM = "International (legacy)"
    ILUSO = "International (legacy)"
    OTHR = "Other/unknown (legacy)"
    PDSH = "Program Directed Sensitive (legacy)"
    PROP = "Protected (legacy)"
    SBIR = "SBIR"
    STTR = "STTR"



def _validate_access_limitation(value: str) -> str:
    if value not in AccessLimitation.__members__:
        raise ValueError(f"Unknown Access Limitation value: {value}")
    return value


# Access limitations are sent by enum *name* (e.g. "UNL"), not by value ("Unlimited").
AccessLimitationCode = Annotated[str, AfterValidator(_validate_access_limitation)]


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
    Submitted = 1
    Pending = 2
    Granted = 3


class PAMSProductSubType(str, Enum):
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


class ProductType(str, Enum):
    """
    Indicates the type of product represented by this record.  Each product type may require or disallow certain fields; for example,
    JA requires a number of "journal-related" fields, while most other types disallow information in these fields.
    """

    AccomplishmentReport = "AR"
    Audiovisual = "AV"
    Book = "B"
    Conference = "CO"
    Dataset = "DA"
    FactSheet = "FS"
    JournalArticle = "JA"
    Miscellaneous = "MI"
    Other = "OT"
    Patent = "P"
    ProgramDocument = "PD"
    SoftwareManual = "SM"
    ThesisDissertation = "TD"
    TechnicalReport = "TR"
    PatentApplication = "PA"


class WorkflowStatus(str, Enum):
    """
    Current processing state of a given revision/record.  Users generally submit in Saved ("SA"), SubmitReleasing ("SR"), or SubmitOSTI ("SO");
    for the latter state, automated workflow processes will move through the other states ultimately to Released ("R").  Revisions will
    remain in Validated ("SV") state until for example media is attached and processed if applicable.  Failure states, such as FailedValidation ("SF")
    and FailedRelease ("SX") should have explanations in the revision audit log information.
    """

    Saved = "SA"
    SubmitReleasing = "SR"
    SubmitOSTI = "SO"
    Released = "R"
    Validated = "SV"
    FailedValidation = "SF"
    FailedRelease = "SX"


class Record(BaseModel):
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

    model_config = ConfigDict(validate_assignment=True)

    osti_id: int | None = None
    workflow_status: str | None = None
    access_limitations: list[AccessLimitationCode] | None = Field(default_factory=list)
    access_limitation_other: str | None = None
    announcement_codes: list[str] = Field(default_factory=list)
    availability: str | None = None
    edition: str | None = None
    volume: str | None = None
    conference_information: str | None = None
    conference_type: str | None = None
    contract_award_date: date | None = None
    country_publication_code: str | None = "US"
    doe_funded_flag: str | None = None
    doe_supported_flag: bool | None = None
    doi: str | None = None
    doi_infix: str | None = None
    edit_reason: str | None = None
    geolocations: list[Geolocation] = Field(default_factory=list)
    format_information: str | None = None
    invention_disclosure_flag: bool | None = None
    issue: str | None = None
    journal_license_url: str | None = None
    journal_name: str | None = None
    journal_open_access_flag: str | None = None
    journal_type: str | None = None
    keywords: list[str] = Field(default_factory=list)
    languages: list[str] = Field(default=["English"])
    monographic_title: str | None = None
    opn_addressee: str | None = None
    opn_declassified_date: date | None = None
    opn_declassified_status: str | None = None
    opn_document_categories: list[str] = Field(default_factory=list)
    opn_document_location: str | None = None
    opn_fieldoffice_acronym_code: str | None = None
    other_information: list[str] = Field(default_factory=list)
    ouo_release_date: date | None = None
    pams_publication_status: str | None = None
    pams_publication_status_other: str | None = None
    pams_authors: str | None = None
    pams_editors: str | None = None
    pams_product_sub_type: int | None = None
    pams_patent_country_code: str | None = None
    pams_transnational_patent_office: str | None = None
    paper_flag: bool | None = None
    patent_assignee: str | None = None
    patent_file_date: date | None = None
    patent_priority_date: date | None = None
    pdouo_exemption_number: str | None = None
    peer_reviewed_flag: bool | None = None
    product_size: str | None = None
    product_type: ProductType
    product_type_other: str | None = None
    prot_flag: str | None = None
    prot_data_other: str | None = None
    prot_release_date: date | None = None
    publication_date: date | None = None
    publication_date_text: str | None = None
    publisher_information: str | None = None
    related_doc_info: str | None = None
    released_to_osti_date: date | None = None
    releasing_official_comments: str | None = None
    report_period_end_date: date | None = None
    report_period_start_date: date | None = None
    report_types: list[str] = Field(default_factory=list)
    report_type_other: str | None = None
    sbiz_flag: str | None = None
    sbiz_phase: str | None = None
    sbiz_previous_contract_number: str | None = None
    sbiz_release_date: date | None = None
    site_ownership_code: str | None = None
    site_unique_id: str | None = None
    subject_category_code: list[str] = Field(default_factory=list)
    subject_category_code_legacy: list[str] = Field(default_factory=list)
    title: str
    description: str | None = None
    identifiers: list[Identifier] = Field(default_factory=list)
    persons: list[Person] = Field(default_factory=list)
    organizations: list[Organization] = Field(default_factory=list)
    related_identifiers: list[RelatedIdentifier] = Field(default_factory=list)
    site_url: str | None = None


    @field_validator("publication_date", mode="before")
    @classmethod
    def parse_date(cls, value) -> date | None:
        """
        Define several acceptable date-string formats to parse.
        """
        format_strings = ["%m/%d/%Y", "%m/%d/%y", "%Y-%m-%d"]

        # if already a date (or explicitly unset), we're done here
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


class RecordResponse(Record):
    """
    Define the parameters of a Record as a response from either query or post/put requests, as
    returned by the API.  Includes certain read-only values set administratively by the API.
    """

    revision: int | None = None
    added_by: int | None = None
    edited_by: int | None = None
    collection_type: str | None = None
    date_metadata_added: datetime | None = None
    date_metadata_updated: datetime | None = None
    date_submitted_to_osti_first: datetime | None = None
    date_submitted_to_osti_last: datetime | None = None
    date_released_first: datetime | None = None
    date_released_last: datetime | None = None
    date_valid_start: datetime | None = None
    date_valid_end: datetime | None = None
    sensitivity_flag: str | None = None
    hidden_flag: bool | None = False
    media: list[MediaInfo] = Field(default_factory=list)
    audit_logs: list[AuditLog] = Field(default_factory=list)
