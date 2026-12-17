
from sqlalchemy.orm import Session

from app.data_access.models.problem_report_model import ProblemReportModel
from app.domain.entities.problem_report import ProblemReport
from app.domain.entities.report_status import ReportStatus


class ReportRepository:

    def __init__(self, db: Session):
        self.db = db

    def save(self, report: ProblemReport):
        db_report = ProblemReportModel(
            citizen_id=report.citizen_id,
            title=report.title,
            description=report.description,
            category_id=report.category_id,
            location_id=report.location_id,
            created_at=report.created_at,
            status=report.status
        )

        self.db.add(db_report)
        self.db.commit()
        self.db.refresh(db_report)

        return self._to_entity(db_report)

    def find_by_id(self, report_id: int):
        db_report = self.db.query(ProblemReportModel).filter(
            ProblemReportModel.report_id == report_id
        ).first()

        if db_report is None:
            return None

        return self._to_entity(db_report)

    def find_by_citizen(self, citizen_id: int):
        reports = self.db.query(ProblemReportModel).filter(
            ProblemReportModel.citizen_id == citizen_id
        ).all()

        return [self._to_entity(report) for report in reports]

    def update(self, report: ProblemReport):
        db_report = self.db.query(ProblemReportModel).filter(
            ProblemReportModel.report_id == report.report_id
        ).first()

        if db_report is None:
            raise ValueError("Raportimi nuk u gjet.")

        db_report.status = report.status

        self.db.commit()
        self.db.refresh(db_report)

        return self._to_entity(db_report)

    @staticmethod
    def _to_entity(db_report):
        return ProblemReport(
            report_id=db_report.report_id,
            citizen_id=db_report.citizen_id,
            title=db_report.title,
            description=db_report.description,
            category_id=db_report.category_id,
            location_id=db_report.location_id,
            created_at=db_report.created_at,
            status=ReportStatus(db_report.status)
        )
