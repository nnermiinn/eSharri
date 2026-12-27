from backend.domain.offers.assistance_offer import AssistanceOffer
from backend.domain.offers.offer_status import OfferStatus


class OfferDomain:

    def __init__(self, offer_repository):
        self.offer_repository = offer_repository

    def create_offer(
        self,
        provider_id: int,
        report_id: int,
        description: str
    ) -> int:

        offer = AssistanceOffer(
            provider_id=provider_id,
            report_id=report_id,
            description=description.strip()
        )

        return self.offer_repository.save(offer)

    def change_offer_status(
        self,
        offer_id: int,
        new_status: OfferStatus
    ):

        offer = self.offer_repository.find_for_update(offer_id)

        if offer is None:
            raise LookupError("Oferta nuk ekziston.")

        offer.change_status(OfferStatus(new_status))

        self.offer_repository.save(offer)

    def get_provider_offers(
        self,
        provider_id: int,
        page: int = 1,
        size: int = 20
    ):

        if provider_id <= 0:
            raise ValueError("ID e ofruesit nuk është valide.")

        return self.offer_repository.find_by_provider(
            provider_id, page, size
        )

    def get_offers_for_review(
        self,
        status: OfferStatus | None = None,
        page: int = 1,
        size: int = 20
    ):

        return self.offer_repository.find_for_review(
            status, page, size
        )