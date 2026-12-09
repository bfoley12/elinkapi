import datetime

from pydantic import Field

from .access_limitation import AccessLimitation
from .media_file import MediaFile, UrlType
from .utils import ElinkResponseModel


class MediaInfo(ElinkResponseModel):
    """
    Information about an associated "media set" for this product.  A media set is defined as one or more
    files or URLs to full text, along with any derived content (such as OCR versions, text extracted from
    full text, cached URL contents, etc.) generated during media processing.

    Most fields are administrative, and set during processing.  An entire set is uniquely identified by
    its media_id, and will be also associated with the osti_id of the record to which it is attached.

    The status value generally will indicate its processing status; "C" indicates completed, "P" indicates
    in processing, "X" indicating a failure during media processing.

    See MediaFile class for additional information on individual files or URLs making up this media set.
    """

    media_id: int | None = None
    revision: int | None = None
    osti_id: int | None = None
    access_limitations: list[AccessLimitation] = Field(default_factory=list)
    status: str | None = None
    added_by: int | None = None
    document_page_count: int | None = None
    mime_type: str | None = None
    media_title: str | None = Field(default=None, max_length=500)
    media_location: UrlType | None = None
    media_source: str | None = None
    date_added: datetime.datetime | None = None
    date_updated: datetime.datetime | None = None
    date_valid_start: datetime.datetime | None = Field(
        default=None,
        deprecated="Not in the E-Link 2 MediaSet schema; removed in 0.7.0",
    )
    date_valid_end: datetime.datetime | None = None
    files: list[MediaFile] | None = None
