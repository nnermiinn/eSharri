
from app.domain.entities.report_status import ReportStatus
from app.domain.entities.report_status_history import ReportStatusHistory
from app.domain.rules.report_status_strategy import (
    StandardReportStatusStrategy
)


class ReportStatusService:

    def __init__(self, report_repository, history_repository):
        self.report_repository = report_repository
        self.history_repository = history_repository
        self.status_strategy = StandardReportStatusStrategy()

    def change_status(
        self,
        report_id: int,
        new_status: ReportStatus,
        administrator_id: int,
        note: str = ""
    ):

        report = self.report_repository.find_by_id(report_id)

        if report is None:
            raise ValueError("Raportimi nuk u gjet.")

        if not self.status_strategy.can_transition(
            report.status,
            new_status
        ):
            raise ValueError(
                f"Ndryshimi nga {report.status.value} "
                f"në {new_status.value} nuk lejohet."
            )

        report.status = new_status

        history = ReportStatusHistory(
            report_id=report_id,
            new_status=new_status,
            changed_by=administrator_id,
            note=note
        )

        self.report_repository.update(report)
        self.history_repository.save(history)

        return report
