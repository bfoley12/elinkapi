from .utils import DocStrEnum


class AccessLimitation(DocStrEnum):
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

    # values listed by the E-Link 2 record schema
    UNL = "UNL", "Unlimited announcement"
    OPN = (
        "OPN",
        "OpenNET; requires opn_declassified_status, opn_declassified_date, identifier of type OPN_ACC",
    )
    CPY = "CPY", "Copyright restriction on part or all of the contents of this product"
    CUI = (
        "CUI",
        "Controlled Unclassified Information; include specific (cui_specified_categories) and/or basic categories (cui_basic_categories) as applicable",
    )
    OUO = "OUO", "Official use only (often combined with other limited values)"
    ECI = "ECI", "Export-controlled information; requires pdouo_exemption_number"
    PROT = (
        "PROT",
        "Protected data (e.g., CRADA); requires prot_flag and pdouo_exemption_number; OTHER requires prot_data_other",
    )
    PAT = "PAT", "Patented information; requires pdouo_exemption_number"
    LRD = "LRD", "Limited Rights Data; requires pdouo_exemption_number"
    PDOUO = "PDOUO", "Program-determined OUO; requires pdouo_exemption_number"
    NNPI = "NNPI", "Naval Nuclear Propulsion Info"
    INTL = "INTL", "International data"
    PDSH = "PDSH", "Program Directed Sensitive (legacy)"
    PROP = "PROP", "Protected (legacy)"
    OTHR = "OTHR", "Other/unknown (legacy)"
    USO = "USO", "Listed in the E-Link 2 record schema without a description"
    NAT = "NAT", "Listed in the E-Link 2 record schema without a description"

    # not in the schema enum; still accepted so older records parse
    AT = "AT", "Applied Technology (legacy)", True
    SSI = (
        "SSI",
        "Security sensitive information; documented in the API description but absent from the schema enum",
        True,
    )
    ILLIM = "ILLIM", "International (legacy)", True
    ILUSO = "ILUSO", "International (legacy)", True
    SBIR = "SBIR", "SBIR (legacy); use sbiz_flag instead", True
    STTR = "STTR", "STTR (legacy); use sbiz_flag instead", True
