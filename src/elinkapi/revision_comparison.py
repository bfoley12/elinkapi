from pydantic import BaseModel, ConfigDict


class RevisionComparison(BaseModel):
    model_config = ConfigDict(validate_assignment=True)

    pointer: str
    left: str
    right: str
