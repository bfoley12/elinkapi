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


# Set while an API response is being parsed, so data the server returns
# (which may legitimately carry legacy values) does not raise warnings.
_PARSING_RESPONSE: ContextVar[bool] = ContextVar("_PARSING_RESPONSE", default=False)


# trailing separator so a sibling directory (e.g. "elinkapi_extras") isn't internal
_INTERNAL_DIRS = (
    os.path.join(os.path.dirname(os.path.abspath(__file__)), ""),
    os.path.join(os.path.dirname(os.path.abspath(pydantic.__file__)), ""),
)


def _caller_stacklevel() -> int:
    """
    Stack level of the first frame outside elinkapi and pydantic, so a warning
    points at user code whether it came from construction or assignment.
    """
    frame, level = sys._getframe(1), 1
    while frame is not None and frame.f_code.co_filename.startswith(_INTERNAL_DIRS):
        frame, level = frame.f_back, level + 1
    return level


def warn_deprecated(what: str) -> None:
    """Issue a DeprecationWarning unless an API response is being parsed."""
    if not _PARSING_RESPONSE.get():
        warnings.warn(what, DeprecationWarning, stacklevel=_caller_stacklevel())


def _deprecated_members(value: Any):
    """Yield every deprecated enum member in a field value (scalar or list)."""
    items = value if isinstance(value, (list, tuple, set)) else [value]
    for item in items:
        if isinstance(item, Enum) and getattr(item, "deprecated", False):
            yield item


def _describe(member: Enum) -> str:
    return (
        f"{type(member).__name__}.{member.name} ({member.value!r}) is deprecated: "
        f"{member.__doc__ or 'not in the E-Link 2 record schema'}"
    )


class ElinkModel(BaseModel):
    """
    Base for every E-Link data model.

    * ``extra="allow"`` keeps fields this package does not model yet, so a
      record fetched from the API and sent back is not silently stripped.
      Building a model yourself with fields it does not define (usually a
      typo) emits a ``UserWarning``, since those fields are sent as-is.
    * Setting a field marked ``Field(deprecated=...)``, or using an enum value
      marked deprecated, emits a ``DeprecationWarning`` once: on construction
      for the fields given, and on assignment for the field assigned.

    None of these warnings fire while an API response is being parsed.
    """

    model_config = ConfigDict(validate_assignment=True, extra="allow")

    def _warn_for_field(self, name: str) -> None:
        info = type(self).model_fields.get(name)
        if info is not None and info.deprecated:
            warn_deprecated(f"{type(self).__name__}.{name} is deprecated: {info.deprecated}")
        # read through __dict__ so deprecated fields don't also trigger pydantic's warning
        for member in _deprecated_members(self.__dict__.get(name)):
            warn_deprecated(_describe(member))

    def model_post_init(self, context: Any, /) -> None:
        # runs once per construction (not on assignment), inside validation,
        # so nested models parsed from a response see _PARSING_RESPONSE
        if _PARSING_RESPONSE.get():
            return
        for name in self.model_fields_set:
            self._warn_for_field(name)
        if self.model_extra:
            warnings.warn(
                f"{type(self).__name__} got field(s) it does not define: "
                f"{sorted(self.model_extra)}; they will be sent to E-Link as-is",
                UserWarning,
                stacklevel=_caller_stacklevel(),
            )

    def __setattr__(self, name: str, value: Any) -> None:
        super().__setattr__(name, value)
        if name in type(self).model_fields and not _PARSING_RESPONSE.get():
            self._warn_for_field(name)


class ElinkResponseModel(ElinkModel):
    """
    Base for models parsed from API responses. Validation, including of nested
    models, runs without deprecation warnings: the server may return legacy
    values on older records.
    """

    @model_validator(mode="wrap")
    @classmethod
    def _parse_quietly(cls, data: Any, handler):
        token = _PARSING_RESPONSE.set(True)
        try:
            return handler(data)
        finally:
            _PARSING_RESPONSE.reset(token)
