
from dataclasses import dataclass, field
from datetime import datetime, timezone

from app.domain.entities.report_status import ReportStatus


@dataclass
class ProblemReport:
    citizen_id: int
    title: str
    description: str
    category_id: int
    location_id: int

    report_id: int | None = None
    created_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    status: ReportStatus = ReportStatus.SUBMITTED

    def __post_init__(self):
        if not self.title.strip():
            raise ValueError("Titulli nuk mund të jetë bosh.")

        if not self.description.strip():
            raise ValueError("Përshkrimi nuk mund të jetë bosh.")

        if self.citizen_id <= 0:
            raise ValueError("ID e qytetarit duhet të jetë pozitive.")

        if self.category_id <= 0:
            raise ValueError("ID e kategorisë duhet të jetë pozitive.")

        if self.location_id <= 0:
            raise ValueError("ID e lokacionit duhet të jetë pozitive.")
