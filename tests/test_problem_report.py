
from datetime import datetime

from backend.domain.reports.problem_report import ProblemReport


report = ProblemReport(
    report_id=1,
    title="Problem me ndriçimin publik",
    description="Në rrugën kryesore nuk funksionojnë dritat.",
    created_at=datetime.now(),
    status="Pending"
)

print(report)
