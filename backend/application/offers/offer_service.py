from backend.domain.offers.offer_status import OfferStatus
from backend.domain.users.local_provider import LocalProvider
from backend.domain.users.administrator import Administrator


class OfferService:

    def __init__(
        self,
        offer_domain,
        published_report_service,
        transaction
    ):

        self.offer_domain = offer_domain
        self.published_report_service = published_report_service
        self.transaction = transaction

    def list_published_reports(
        self, actor, filters=None, page=1, size=20
    ):

        self._require_provider(actor)

        return self.published_report_service.get_published_reports(
            filters, page=page, size=size
        )

    def submit_offer(
        self,
        actor,
        report_id: int,
        description: str
    ):

        self._require_provider(actor)

        with self.transaction.atomic():

            verified_id = (
                self.published_report_service
                .lock_published_for_offer(report_id)
            )

            return self.offer_domain.create_offer(
                actor.user_id,
                verified_id,
                description
            )

    def get_provider_offers(self, actor, page=1, size=20):

        self._require_provider(actor)

        return self.offer_domain.get_provider_offers(
            actor.user_id, page, size
        )

    def get_offers_for_review(
        self,
        actor,
        status: OfferStatus | None = None,
        page=1,
        size=20
    ):

        self._require_admin(actor)

        return self.offer_domain.get_offers_for_review(
            status, page, size
        )

    def change_offer_status(
        self,
        actor,
        offer_id: int,
        new_status: OfferStatus
    ):

        self._require_admin(actor)

        with self.transaction.atomic():

            self.offer_domain.change_offer_status(
                offer_id, new_status
            )

    @staticmethod
    def _require_provider(actor):

        if not isinstance(actor, LocalProvider):
            raise PermissionError(
                "Vetëm ofruesit lokalë lejohen."
            )

    @staticmethod
    def _require_admin(actor):

        if not isinstance(actor, Administrator):
            raise PermissionError(
                "Vetëm administratori lejohet."
            )