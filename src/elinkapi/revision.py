import datetime

from pydantic import BaseModel, ConfigDict

from .record import WorkflowStatus


class Revision(BaseModel):
    model_config = ConfigDict(validate_assignment=True)

    osti_id: int
    revision: int
    date_valid_start: datetime.datetime
    date_valid_end: datetime.datetime | None = None
    workflow_status: WorkflowStatus
