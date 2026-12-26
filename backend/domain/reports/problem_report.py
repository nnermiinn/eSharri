
from dataclasses import dataclass
from datetime import datetime


@dataclass
class ProblemReport:
    report_id: int
    title: str
    description: str
    created_at: datetime
    status: str
