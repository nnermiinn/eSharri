
from abc import ABC, abstractmethod

from app.domain.entities.report_status import ReportStatus


class ReportStatusStrategy(ABC):

    @abstractmethod
    def can_transition(
        self,
        current_status: ReportStatus,
        new_status: ReportStatus
    ) -> bool:
        pass


class StandardReportStatusStrategy(ReportStatusStrategy):

    ALLOWED_TRANSITIONS = {
        ReportStatus.SUBMITTED: {
            ReportStatus.UNDER_REVIEW
        },
        ReportStatus.UNDER_REVIEW: {
            ReportStatus.PUBLISHED,
            ReportStatus.REJECTED
        },
        ReportStatus.PUBLISHED: {
            ReportStatus.IN_PROGRESS,
            ReportStatus.RESOLVED
        },
        ReportStatus.IN_PROGRESS: {
            ReportStatus.RESOLVED
        },
        ReportStatus.RESOLVED: set(),
        ReportStatus.REJECTED: set()
    }

    def can_transition(
        self,
        current_status: ReportStatus,
        new_status: ReportStatus
    ) -> bool:
        allowed = self.ALLOWED_TRANSITIONS.get(current_status, set())
        return new_status in allowed
