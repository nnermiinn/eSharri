from datetime import timezone

from sqlalchemy import select, func
from sqlalchemy.orm import Session

from backend.data_access.offers.models import AssistanceOfferModel
from backend.domain.offers.assistance_offer import AssistanceOffer
from backend.domain.offers.offer_status import OfferStatus


class AssistanceOfferRepository:

    def __init__(self, session: Session):
        self.session = session

    def save(self, offer: AssistanceOffer) -> int:

        if offer.offer_id is None:
            model = AssistanceOfferModel(
                provider_id=offer.provider_id,
                report_id=offer.report_id,
                description=offer.description.strip(),
                created_at=offer.created_at.astimezone(
                    timezone.utc
                ).replace(tzinfo=None),
                status=offer.status
            )

            self.session.add(model)

        else:
            model = self.session.get(
                AssistanceOfferModel,
                offer.offer_id
            )

            if model is None:
                raise ValueError("Oferta nuk ekziston.")

            model.status = offer.status

        self.session.flush()

        return model.offer_id

    def find_for_update(self, offer_id: int):

        statement = (
            select(AssistanceOfferModel)
            .where(AssistanceOfferModel.offer_id == offer_id)
            .with_for_update()
        )

        model = self.session.execute(statement).scalar_one_or_none()

        if model is None:
            return None

        return self._to_entity(model)

    def find_by_provider(
        self, provider_id: int, page: int = 1, size: int = 20
    ):

        statement = select(AssistanceOfferModel).where(
            AssistanceOfferModel.provider_id == provider_id
        )

        return self._find_page(statement, page, size)

    def find_for_review(
        self, status: OfferStatus | None = None,
        page: int = 1, size: int = 20
    ):

        statement = select(AssistanceOfferModel)

        if status is not None:
            statement = statement.where(
                AssistanceOfferModel.status == status
            )

        return self._find_page(statement, page, size)

    def _find_page(self, statement, page: int, size: int):

        if page < 1 or not 1 <= size <= 100:
            raise ValueError("Faqëzimi nuk është valid.")

        total = self.session.scalar(
            select(func.count()).select_from(statement.subquery())
        )

        statement = (
            statement
            .order_by(
                AssistanceOfferModel.created_at.desc(),
                AssistanceOfferModel.offer_id.desc()
            )
            .offset((page - 1) * size)
            .limit(size)
        )

        models = self.session.scalars(statement).all()

        return {
            "items": [self._to_entity(model) for model in models],
            "total": total,
            "page": page,
            "size": size
        }

    @staticmethod
    def _to_entity(model: AssistanceOfferModel):

        return AssistanceOffer(
            offer_id=model.offer_id,
            provider_id=model.provider_id,
            report_id=model.report_id,
            description=model.description,
            created_at=model.created_at.replace(tzinfo=timezone.utc),
            status=model.status
        )