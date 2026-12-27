from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

from backend.domain.offers.offer_status import OfferStatus


class OfferCreate(BaseModel):
    report_id: int = Field(gt=0)
    description: str

    @field_validator("description")
    @classmethod
    def validate_description(cls, value):
        if not value.strip():
            raise ValueError("Përshkrimi nuk mund të jetë bosh.")

        return value.strip()


class OfferStatusUpdate(BaseModel):
    status: OfferStatus


class OfferResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    offer_id: int
    provider_id: int
    report_id: int
    description: str
    created_at: datetime
    status: OfferStatus


class OfferPage(BaseModel):
    items: list[OfferResponse]
    total: int
    page: int
    size: int


class OfferCreated(BaseModel):
    offer_id: int