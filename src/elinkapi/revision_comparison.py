from .utils import ElinkResponseModel


class RevisionComparison(ElinkResponseModel):
    pointer: str
    left: str
    right: str
