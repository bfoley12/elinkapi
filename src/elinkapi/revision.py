import datetime

from .utils import ElinkResponseModel

from .record import WorkflowStatus


class Revision(ElinkResponseModel):
    osti_id: int
    revision: int
    date_valid_start: datetime.datetime
    date_valid_end: datetime.datetime | None = None
    workflow_status: WorkflowStatus
