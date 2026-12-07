from enum import Enum

from pydantic import BaseModel, ConfigDict, Field

from .affiliation import Affiliation
from .contribution import Contribution


class PersonType(str, Enum):
    """
    Defines the primary "type" of this Person in relation to the record or product.  For CONTRIBUTING
    persons, the contributor_type is also expected.
    """

    AUTHOR = "AUTHOR"
    CONTRIBUTING = "CONTRIBUTING"
    CONTACT = "CONTACT"
    PROTECTED_EMAIL = "PROT_CE"
    PROTECTED_RELEASER = "PROT_RO"
    RELEASE = "RELEASE"
    BUSINESS_OFFICIAL = "SBIZ_BO"
    PRINCIPAL_INVESTIGATOR = "SBIZ_PI"


class Person(BaseModel):
    """
    Class representing a particular Person involved in production, maintenance, or distribution of this
    product.  This includes authors, contributors, contact information, releasing official, and others.

    Each Person has a defined Type (see Person.Type enumeration) to indicate the primary relation of this
    person to the record.  For CONTRIBUTING type, it is expected the contributor_type to detail the type of
    contribution this person provided, defined by contribution.Contribution enumeration.
    """

    model_config = ConfigDict(validate_assignment=True)

    type: PersonType
    first_name: str | None = None
    middle_name: str | None = None
    last_name: str
    orcid: str | None = None
    phone: str | None = None
    email: list[str] = Field(default_factory=list)
    affiliations: list[Affiliation] = Field(default_factory=list)
    contributor_type: Contribution | None = None

    def add_email(self, address: str):
        """
        Add a contact email to this person.
        """
        self.email.append(address)

    def add_affiliation(self, affiliation: Affiliation):
        """
        Add an affiliation to this Person.
        """
        self.affiliations.append(affiliation)

