from enum import Enum

from pydantic import Field

from .affiliation import Affiliation
from .contribution import Contribution
from .utils import ElinkModel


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


class Person(ElinkModel):
    """
    Class representing a particular Person involved in production, maintenance, or distribution of this
    product.  This includes authors, contributors, contact information, releasing official, and others.

    Each Person has a defined Type (see Person.Type enumeration) to indicate the primary relation of this
    person to the record.  For CONTRIBUTING type, it is expected the contributor_type to detail the type of
    contribution this person provided, defined by contribution.Contribution enumeration.
    """

    type: PersonType
    first_name: str | None = Field(default=None, max_length=50)
    middle_name: str | None = Field(default=None, max_length=50)
    last_name: str = Field(max_length=60)
    orcid: str | None = None
    phone: str | None = Field(default=None, max_length=30)
    email: list[str] = Field(default_factory=list)
    affiliations: list[Affiliation] = Field(default_factory=list)
    contributor_type: Contribution | None = None
    osti_user_id: int | None = None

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

