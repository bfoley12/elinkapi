from pydantic import BaseModel, ConfigDict, Field, model_validator

from .utils import Validation


class Affiliation(BaseModel):
    """
    Data model for Person affiliations.

    Must contain one or both of "name" or "ror_id" values.
    "ror_id" is validated against a given pattern for proper format according to ror.org specifications.
    """

    model_config = ConfigDict(validate_assignment=True)

    name: str | None = None
    ror_id: str | None = Field(default=None, pattern=Validation.ROR_ID_PATTERN)

    @model_validator(mode="after")
    def name_or_ror(self):
        if not self.name and not self.ror_id:
            raise ValueError("Either name and/or ROR ID value is required.")
        return self
