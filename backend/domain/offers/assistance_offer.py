from dataclasses import dataclass, field
from datetime import datetime, timezone

from backend.domain.offers.offer_status import OfferStatus
from backend.domain.offers.offer_rules import OfferRules


@dataclass
class AssistanceOffer:

    provider_id: int
    report_id: int
    description: str

    offer_id: int | None = None

    created_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    status: OfferStatus = OfferStatus.SUBMITTED

    def __post_init__(self):
        if self.provider_id <= 0:
            raise ValueError("ID e ofruesit duhet të jetë pozitive.")

        if self.report_id <= 0:
            raise ValueError("ID e raportimit duhet të jetë pozitive.")

        OfferRules.validate_description(self.description)

    def change_status(self, new_status: OfferStatus):
        OfferRules.validate_transition(self.status, new_status)
        self.status = new_status