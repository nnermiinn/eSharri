
from dataclasses import dataclass, field
from datetime import datetime, timezone

from app.domain.entities.report_status import ReportStatus


@dataclass
class ReportStatusHistory:
    report_id: int
    new_status: ReportStatus
    changed_by: int
    note: str = ""

    history_id: int | None = None
    changed_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    def __post_init__(self):
        if self.report_id <= 0:
            raise ValueError("ID e raportimit duhet të jetë pozitive.")

        if self.changed_by <= 0:
            raise ValueError("ID e përdoruesit duhet të jetë pozitive.")

        if not isinstance(self.new_status, ReportStatus):
            raise ValueError("Statusi i ri nuk është valid.")
