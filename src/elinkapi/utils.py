from contextvars import ContextVar
from enum import Enum, StrEnum
from typing import Any, Self
import os
import re
import sys
import warnings

import pydantic
from pydantic import (
    BaseModel,
    ConfigDict,
    GetJsonSchemaHandler,
    model_validator,
)
from pydantic_core import core_schema

from .exceptions import (
    BadRequestException,
    ConflictException,
    ForbiddenException,
    NotFoundException,
    ServerException,
    UnauthorizedException,
)


class Validation:
    ROR_ID_PATTERN = re.compile(
        r"^(?:(?:(http(s?)://)?(?:ror\.org\/)))?(0[a-hj-km-np-tv-z|0-9]{6}[0-9]{2})$"
    )

    @classmethod
    def handle_response(self, response):
        """Evaluates the response and selects the appropriate action based on
        the status code

        Arguments:
            response -- response from E-Link 2.0

        Raises:
            UnauthorizedException: API token not provided with request
            ForbiddenException: User is not allowed to access resource, or user authorization failure
            NotFoundException: Requested object could not be found
            ConflictException: Resource already exists, usually duplicate media submission
            BadRequestException: Issue with the submitted json, see error message for details
            ServerException: Unknown error, for backend service failure

        Returns:
            Either the successful response or the appropriate exception is raised
        """
        if response.status_code in [200, 201, 204]:
            return response
        elif response.status_code == 400:
            raise BadRequestException(
                response.text if response.text else "Bad request or validation error."
            )
        elif response.status_code == 401:
            raise UnauthorizedException("No user account information supplied.")
        elif response.status_code == 403:
            raise ForbiddenException(
                response.text if response.text else "Access denied."
            )
        elif response.status_code == 404:
            raise NotFoundException(
                response.text if response.text else "Resource not on file."
            )
        elif response.status_code == 409:
            raise ConflictException(
                "Conflict, URL or file is already associated with this record."
            )
        else:  # 500
            raise ServerException(
                "ELINK service is not available or unknown connection error."
            )

class DocStrEnum(StrEnum):
    """Enables attaching documentation to values in a StrEnum

    Ie.
        ```python
        class MyEnum(DocStrEnum):
            FOO = ("foo", "a value in the enum of 'foo'")
            # Can also drop the tuple grouping
            BAR = "bar", "still a valid description"
            # A third element marks the value deprecated
            OLD = "old", "no longer in the E-Link schema", True
        ```

    Deprecated values still validate, but models built on ``ElinkModel`` emit a
    ``DeprecationWarning`` when one is used outside an API response.
    """

    deprecated: bool

    def __new__(cls, value: str, doc: str | None = None, deprecated: bool = False) -> Self:
        obj = str.__new__(cls, value)
        obj._value_ = value
        obj.__doc__ = doc
        obj.deprecated = deprecated
        return obj

    @classmethod
    def __get_pydantic_json_schema__(
        cls, cs: core_schema.CoreSchema, handler: GetJsonSchemaHandler
    ) -> dict[str, Any]:
        schema = handler.resolve_ref_schema(handler(cs))
        schema["oneOf"] = [
            {
                "const": m.value,
                **({"description": m.__doc__} if m.__doc__ else {}),
                **({"deprecated": True} if m.deprecated else {}),
            }
            for m in cls
        ]
        return schema
