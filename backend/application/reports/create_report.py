
from datetime import datetime

from backend.domain.reports.problem_report import ProblemReport


def create_report(
    report_id: int,
    title: str,
    description: str
) -> ProblemReport:

    if not title.strip():
        raise ValueError("Titulli nuk mund te jete bosh.")

    if not description.strip():
        raise ValueError("Pershkrimi nuk mund te jete bosh.")

    report = ProblemReport(
        report_id=report_id,
        title=title,
        description=description,
        created_at=datetime.now(),
        status="Pending"
    )

    return report
