import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict


class UrlType(str, Enum):
    LOCALLY_HOSTED = "L"
    OFFSITE_URL = "O"


class MediaFile(BaseModel):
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

    Any issues or failures during processing are usually detailed by the
    processing_exceptions value.  The "status" is generally "DONE" for
    those that have completed processing successfully, but may be "OCR"
    indicating awaiting background OCR processing, or "FAIL" if the
    media file failed processing in some way.
    """

    model_config = ConfigDict(validate_assignment=True)

    media_file_id: int | None = None
    media_id: int | None = None
    revision: int | None = None
    parent_media_file_id: int | None = None
    status: str | None = None
    processing_exceptions: str | None = None
    media_type: str | None = None
    url_type: UrlType | None = None
    url: str | None = None
    added_by: int | None = None
    document_page_count: int | None = None
    file_size_bytes: int | None = None
    duration_seconds: int | None = None
    subtitle_tracks: int | None = None
    video_tracks: int | None = None
    mime_type: str | None = None
    media_source: str | None = None
    date_file_added: datetime.datetime | None = None
    date_file_updated: datetime.datetime | None = None

