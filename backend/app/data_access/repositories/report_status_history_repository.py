
from sqlalchemy.orm import Session

from app.data_access.models.report_status_history_model import ReportStatusHistoryModel
from app.domain.entities.report_status_history import ReportStatusHistory


class ReportStatusHistoryRepository:

    def __init__(self, db: Session):
        self.db = db

    def save(self, history: ReportStatusHistory):
        db_history = ReportStatusHistoryModel(
            report_id=history.report_id,
            new_status=history.new_status,
            changed_by=history.changed_by,
            note=history.note,
            changed_at=history.changed_at
        )

        self.db.add(db_history)
        self.db.commit()
        self.db.refresh(db_history)

        return self._to_entity(db_history)

    def find_by_report(self, report_id: int):
        histories = self.db.query(ReportStatusHistoryModel).filter(
            ReportStatusHistoryModel.report_id == report_id
        ).order_by(
            ReportStatusHistoryModel.changed_at.asc()
        ).all()

        return [
            self._to_entity(history)
            for history in histories
        ]

    @staticmethod
    def _to_entity(db_history):
        return ReportStatusHistory(
            history_id=db_history.history_id,
            report_id=db_history.report_id,
            new_status=db_history.new_status,
            changed_by=db_history.changed_by,
            note=db_history.note or "",
            changed_at=db_history.changed_at
        )
