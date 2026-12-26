
from dataclasses import dataclass
from datetime import datetime


@dataclass
class ReportStatusHistory:
    history_id: int
    old_status: str
    new_status: str
    changed_at: datetime
