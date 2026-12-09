from pydantic import Field

from .utils import DocStrEnum, ElinkModel


class RelatedIdentifierType(DocStrEnum):
    """
    Enumeration of each possible "type" of related identifier.
    """

    URL = "URL"
    URN = "URN"
    UPC = "UPC"
    PURL = "PURL"
    PUBMED_ID = "PMID"
    PUBMED_CENTRAL_ID = "PMCID"
    LSID = "LSID"
    LISSN = "LISSN"
    ISTC = "ISTC"
    ISSN = "ISSN"
    ISBN = "ISBN"
    IGSN = "IGSN"
    HANDLE = "Handle"
    EISSN = "EISSN"
    EAN13 = "EAN13"
    DOI = "DOI"
    BIBCODE = "bibcode"
    ARXIV = "arXiv"
    ARK = "ARK"
    URI = "URI"
    UUID = "UUID"
    W3ID = "w3id"
    OTHER = "OTHER"

    # not in the E-Link 2 record schema
    CSTR = "CSTR", "Not in the E-Link 2 record schema", True
    RRID = "RRID", "Not in the E-Link 2 record schema", True
    ISGN = "ISGN", "Not in the E-Link 2 record schema", True


class RelatedIdentifierRelation(DocStrEnum):
    """
    Indicates the relationship of this related identifier to the
    record or product to which it is associated.
    """

    BasedOnData = "BasedOnData"
    Cites = "Cites"
    Compiles = "Compiles"
    Continues = "Continues"
    Describes = "Describes"
    Documents = "Documents"
    Finances = "Finances"
    HasComment = "HasComment"
    HasDerivation = "HasDerivation"
    HasMetadata = "HasMetadata"
    HasPart = "HasPart"
    HasRelatedMaterial = "HasRelatedMaterial"
    HasReply = "HasReply"
    HasReview = "HasReview"
    HasVersion = "HasVersion"
    IsBasedOn = "IsBasedOn"
    IsBasisFor = "IsBasisFor"
    IsCitedBy = "IsCitedBy"
    IsCommentOn = "IsCommentOn"
    IsCompiledBy = "IsCompiledBy"
    IsContinuedBy = "IsContinuedBy"
    IsDataBasisFor = "IsDataBasisFor"
    IsDerivedFrom = "IsDerivedFrom"
    IsDescribedBy = "IsDescribedBy"
    IsDocumentedBy = "IsDocumentedBy"
    IsFinancedBy = "IsFinancedBy"
    IsIdenticalTo = "IsIdenticalTo"
    IsMetadataFor = "IsMetadataFor"
    IsNewVersionOf = "IsNewVersionOf"
    IsObsoletedBy = "IsObsoletedBy"
    IsOriginalFormOf = "IsOriginalFormOf"
    IsPartOf = "IsPartOf"
    IsPreviousVersionOf = "IsPreviousVersionOf"
    IsReferencedBy = "IsReferencedBy"
    IsRelatedMaterial = "IsRelatedMaterial"
    IsReplyTo = "IsReplyTo"
    IsRequiredBy = "IsRequiredBy"
    IsReviewedBy = "IsReviewedBy"
    IsReviewOf = "IsReviewOf"
    IsSourceOf = "IsSourceOf"
    IsSupplementedBy = "IsSupplementedBy"
    IsSupplementTo = "IsSupplementTo"
    IsVariantFormOf = "IsVariantFormOf"
    IsVersionOf = "IsVersionOf"
    Obsoletes = "Obsoletes"
    References = "References"
    Requires = "Requires"
    Reviews = "Reviews"

    # misspelled member name kept as an alias of IsReplyTo
    IsReployTo = "IsReplyTo"

    # not in the E-Link 2 record schema
    Collects = "Collects", "Not in the E-Link 2 record schema", True
    HasExpression = "HasExpression", "Not in the E-Link 2 record schema", True
    HasFormat = "HasFormat", "Not in the E-Link 2 record schema", True
    HasManifestation = "HasManifestation", "Not in the E-Link 2 record schema", True
    HasManuscript = "HasManuscript", "Not in the E-Link 2 record schema", True
    HasPreprint = "HasPreprint", "Not in the E-Link 2 record schema", True
    IsCollectedBy = "IsCollectedBy", "Not in the E-Link 2 record schema", True
    IsExpressionOf = "IsExpressionOf", "Not in the E-Link 2 record schema", True
    IsManifestationOf = "IsManifestationOf", "Not in the E-Link 2 record schema", True
    IsManuscriptOf = "IsManuscriptOf", "Not in the E-Link 2 record schema", True
    IsPreprintOf = "IsPreprintOf", "Not in the E-Link 2 record schema", True
    IsPublishedIn = "IsPublishedIn", "Not in the E-Link 2 record schema", True
    IsTranslationOf = "IsTranslationOf", "Not in the E-Link 2 record schema", True


class RelatedIdentifier(ElinkModel):
    type: RelatedIdentifierType
    relation: RelatedIdentifierRelation
    value: str = Field(max_length=2_000)
