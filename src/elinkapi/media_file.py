import datetime
from enum import Enum
from typing import Any

from pydantic import Field, model_validator

from .utils import ElinkResponseModel


class UrlType(str, Enum):
    LOCALLY_HOSTED = "L"
    OFFSITE_URL = "O"


class MediaFile(ElinkResponseModel):
    """
    Represents a particular full text file or URL associated with a
    MediaSet.

    Each media file or URL is uniquely identified by its media_file_id
    value.  The url_type indicates whether it is "L" (local to OSTI) or
    "O" (offsite URL reference).  The "url" indicates the file pathname or
    offsite URL value of this MediaFile record.

    Many of the other fields are administrative, and supplied during
    media processing by the backend workers, as applicable to the
    media file type.

    The "status" is generally "DONE" for
    those that have completed processing successfully, but may be "OCR"
    indicating awaiting background OCR processing, or "FAIL" if the
    media file failed processing in some way.
    """

    media_file_id: int | None = None
    media_id: int | None = None
    revision: int | None = None
    parent_media_file_id: int | None = None
    status: str | None = None
    checksum: str | None = None
    media_type: str | None = Field(default=None, max_length=1)
    url_type: UrlType | None = None
    url: str | None = Field(default=None, max_length=255)
    added_by_user_id: int | None = None
    document_page_count: int | None = None
    file_size_bytes: int | None = None
    duration_seconds: int | None = None
    subtitle_tracks: int | None = None
    video_tracks: int | None = None
    mime_type: str | None = None
    media_source: str | None = None
    pdf_version: str | None = None
    pdfa_conformance: str | None = None
    pdfa_part: str | None = None
    pdfua_part: str | None = None
    date_file_added: datetime.datetime | None = None
    date_file_updated: datetime.datetime | None = None

    # deprecated: not in the E-Link 2 MediaFile schema
    # excluded from serialization: added_by_user_id carries the value
    added_by: int | None = Field(
        default=None,
        exclude=True,
        deprecated="Renamed added_by_user_id in the E-Link 2 schema; removed in 0.7.0",
    )
    processing_exceptions: str | None = Field(
        default=None,
        deprecated="Not in the E-Link 2 MediaFile schema; removed in 0.7.0",
    )

    @model_validator(mode="before")
    @classmethod
    def _added_by_alias(cls, data: Any) -> Any:
        """Carry a legacy added_by value into added_by_user_id."""
        if isinstance(data, dict) and data.get("added_by") is not None:
            data = {**data}
            data.setdefault("added_by_user_id", data["added_by"])
        return data
