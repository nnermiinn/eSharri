from backend.domain.offers.offer_status import OfferStatus


class OfferRules:

    ALLOWED_TRANSITIONS = {
        OfferStatus.SUBMITTED: (
            OfferStatus.UNDER_REVIEW,
        ),

        OfferStatus.UNDER_REVIEW: (
            OfferStatus.ACCEPTED,
            OfferStatus.DECLINED,
        ),

        OfferStatus.ACCEPTED: (),

        OfferStatus.DECLINED: ()
    }

    @staticmethod
    def validate_description(description: str):
        if not description or not description.strip():
            raise ValueError("Përshkrimi nuk mund të jetë bosh.")

    @classmethod
    def validate_transition(
        cls,
        old_status: OfferStatus,
        new_status: OfferStatus
    ):
        allowed = cls.ALLOWED_TRANSITIONS.get(old_status, ())

        if new_status not in allowed:
            raise ValueError(
                f"Kalimi nga {old_status.value} "
                f"në {new_status.value} nuk lejohet."
            )