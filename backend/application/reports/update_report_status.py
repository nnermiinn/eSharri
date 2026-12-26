
from backend.domain.reports.problem_report import ProblemReport


def update_report_status(
    report: ProblemReport,
    new_status: str
) -> ProblemReport:

    allowed_statuses = [
        "Pending",
        "In Progress",
        "Resolved",
        "Rejected"
    ]

    if new_status not in allowed_statuses:
        raise ValueError("Statusi nuk eshte valid.")

    report.status = new_status

    return report
