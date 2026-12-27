from fastapi import APIRouter, Depends, HTTPException, Query, Response

from backend.application.offers.schemas import (
    OfferCreate,
    OfferStatusUpdate,
    OfferPage,
    OfferCreated
)

from backend.domain.offers.offer_status import OfferStatus


def execute(operation, *args, **kwargs):

    try:
        return operation(*args, **kwargs)

    except PermissionError as error:
        raise HTTPException(
            status_code=403, detail=str(error)
        ) from error

    except LookupError as error:
        raise HTTPException(
            status_code=404, detail=str(error)
        ) from error

    except ValueError as error:
        raise HTTPException(
            status_code=409, detail=str(error)
        ) from error


def create_offer_router(get_offer_service, get_current_user):

    router = APIRouter(prefix="/api", tags=["Offers"])

    @router.get("/reports/published")
    def published_reports(
        category_id: int | None = Query(None, gt=0),
        location_id: int | None = Query(None, gt=0),
        page: int = Query(1, ge=1),
        size: int = Query(20, ge=1, le=100),
        service=Depends(get_offer_service),
        actor=Depends(get_current_user)
    ):

        filters = {
            "category_id": category_id,
            "location_id": location_id
        }

        return execute(
            service.list_published_reports,
            actor, filters, page, size
        )

    @router.post(
        "/offers",
        response_model=OfferCreated,
        status_code=201
    )
    def submit_offer(
        data: OfferCreate,
        service=Depends(get_offer_service),
        actor=Depends(get_current_user)
    ):

        offer_id = execute(
            service.submit_offer,
            actor,
            data.report_id,
            data.description
        )

        return {"offer_id": offer_id}

    @router.get("/offers/mine", response_model=OfferPage)
    def my_offers(
        page: int = Query(1, ge=1),
        size: int = Query(20, ge=1, le=100),
        service=Depends(get_offer_service),
        actor=Depends(get_current_user)
    ):

        return execute(
            service.get_provider_offers,
            actor, page, size
        )

    @router.get("/offers/review", response_model=OfferPage)
    def review_offers(
        status: OfferStatus | None = None,
        page: int = Query(1, ge=1),
        size: int = Query(20, ge=1, le=100),
        service=Depends(get_offer_service),
        actor=Depends(get_current_user)
    ):

        return execute(
            service.get_offers_for_review,
            actor, status, page, size
        )

    @router.patch("/offers/{offer_id}/status", status_code=204)
    def update_status(
        offer_id: int,
        data: OfferStatusUpdate,
        service=Depends(get_offer_service),
        actor=Depends(get_current_user)
    ):

        execute(
            service.change_offer_status,
            actor, offer_id, data.status
        )

        return Response(status_code=204)

    return router