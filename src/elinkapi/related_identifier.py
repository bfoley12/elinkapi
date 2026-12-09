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
    LSID = "LSID"
    LISSN = "LISSIN"
    ISTC = "ISTC"
    ISSN = "ISSN"
    ISGN = "ISGN"
    ISBN = "ISBN"
    HANDLE = "Handle"
    EISSN = "EISSN"
    EAN13 = "EAN13"
    DOI = "DOI"
    BIBCODE = "bibcode"
    ARXIV = "arXiv"
    ARK = "ARK"
    CSTR = "CSTR"
    RRID = "RRID"



class RelatedIdentifierRelation(DocStrEnum):
    """
    Indicates the relationship of this related identifier to the
    record or product to which it is associated.
    """

    BasedOnData = "BasedOnData"
    Cites = "Cites"
    Collects = "Collects"
    Compiles = "Compiles"
    Continues = "Continues"
    Describes = "Describes"
    Documents = "Documents"
    Finances = "Finances"
    HasComment = "HasComment"
    HasDerivation = "HasDerivation"
    HasExpression = "HasExpression"
    HasFormat = "HasFormat"
    HasManifestation = "HasManifestation"
    HasManuscript = "HasManuscript"
    HasMetadata = "HasMetadata"
    HasPart = "HasPart"
    HasPreprint = "HasPreprint"
    HasRelatedMaterial = "HasRelatedMaterial"
    HasReply = "HasReply"
    HasReview = "HasReview"
    HasVersion = "HasVersion"
    IsBasedOn = "IsBasedOn"
    IsBasisFor = "IsBasisFor"
    IsCitedBy = "IsCitedBy"
    IsCollectedBy = "IsCollectedBy"
    IsCommentOn = "IsCommentOn"
    IsCompiledBy = "IsCompiledBy"
    IsContinuedBy = "IsContinuedBy"
    IsDataBasisFor = "IsDataBasisFor"
    IsDerivedFrom = "IsDerivedFrom"
    IsDescribedBy = "IsDescribedBy"
    IsDocumentedBy = "IsDocumentedBy"
    IsExpressionOf = "IsExpressionOf"
    IsFinancedBy = "IsFinancedBy"
    IsIdenticalTo = "IsIdenticalTo"
    IsManifestationOf = "IsManifestationOf"
    IsManuscriptOf = "IsManuscriptOf"
    IsMetadataFor = "IsMetadataFor"
    IsNewVersionOf = "IsNewVersionOf"
    IsObsoletedBy = "IsObsoletedBy"
    IsOriginalFormOf = "IsOriginalFormOf"
    IsPartOf = "IsPartOf"
    IsPreprintOf = "IsPreprintOf"
    IsPreviousVersionOf = "IsPreviousVersionOf"
    IsPublishedIn = "IsPublishedIn"
    IsReferencedBy = "IsReferencedBy"
    IsRelatedMaterial = "IsRelatedMaterial"
    IsReployTo = "IsReplyTo"
    IsRequiredBy = "IsRequiredBy"
    IsReviewedBy = "IsReviewedBy"
    IsReviewOf = "IsReviewOf"
    IsSourceOf = "IsSourceOf"
    IsSupplementedBy = "IsSupplementedBy"
    IsSupplementTo = "IsSupplementTo"
    IsTranslationOf = "IsTranslationOf"
    IsVariantFormOf = "IsVariantFormOf"
    IsVersionOf = "IsVersionOf"
    Obsoletes = "Obsoletes"
    References = "References"
    Requires = "Requires"
    Reviews = "Reviews"


class RelatedIdentifier(BaseModel):
    model_config = ConfigDict(validate_assignment=True)

class RelatedIdentifier(ElinkModel):
    type: RelatedIdentifierType
    relation: RelatedIdentifierRelation
    value: str
