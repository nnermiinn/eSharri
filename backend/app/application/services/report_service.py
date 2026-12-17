
from app.domain.entities.problem_report import ProblemReport
from app.domain.entities.report_status import ReportStatus


class ReportService:

    def __init__(self, report_repository):
        self.report_repository = report_repository

    def create_report(
        self,
        citizen_id: int,
        title: str,
        description: str,
        category_id: int,
        location_id: int
    ) -> ProblemReport:

        report = ProblemReport(
            citizen_id=citizen_id,
            title=title,
            description=description,
            category_id=category_id,
            location_id=location_id,
            status=ReportStatus.SUBMITTED
        )

        return self.report_repository.save(report)

    def get_citizen_reports(self, citizen_id: int):
        return self.report_repository.find_by_citizen(citizen_id)
