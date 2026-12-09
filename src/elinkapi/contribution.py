from .utils import DocStrEnum

class Contribution(DocStrEnum):
    """
    Defines the type of contribution for each CONTRIBUTING Person or Organization involved in the
    associated Record or product.  Definitions of these types are available on the E-Link online
    API documentation at https://www.osti.gov/elink2api/#tag/person_model 
    """
    Chair="Chair"
    ContactPerson = "ContactPerson", "Not in the E-Link 2 record schema", True
    DataCollector="DataCollector"
    DataCurator="DataCurator"
    DataManager="DataManager"
    Distributor="Distributor"
    Editor="Editor"
    HostingInstitution="HostingInstitution"
    Producer="Producer"
    ProjectLeader="ProjectLeader"
    ProjectManager="ProjectManager"
    ProjectMember="ProjectMember"
    Reader = "Reader", "Not in the E-Link 2 record schema", True
    RegistrationAgency="RegistrationAgency"
    RegistrationAuthority="RegistrationAuthority"
    RelatedPerson="RelatedPerson"
    Researcher = "Researcher", "Not in the E-Link 2 record schema", True
    ResearchGroup = "ResearchGroup", "Not in the E-Link 2 record schema", True
    Reviewer="Reviewer"
    ReviewerExternal="ReviewerExternal"
    ReviewAssistant="ReviewAssistant"
    RightsHolder="RightsHolder"
    Sponsor = "Sponsor", "Not in the E-Link 2 record schema", True
    StatsReviewer="StatsReviewer"
    Supervisor="Supervisor"
    Translator="Translator"
    WorkPackageLeader="WorkPackageLeader"
    Other="Other"
