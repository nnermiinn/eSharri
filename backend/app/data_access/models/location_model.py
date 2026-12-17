
from sqlalchemy import Column, Integer, String, Float

from app.data_access.connection import Base


class LocationModel(Base):
    __tablename__ = "locations"

    location_id = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    village = Column(
        String(100),
        nullable=False
    )

    address = Column(
        String(255),
        nullable=False
    )

    latitude = Column(
        Float,
        nullable=True
    )

    longitude = Column(
        Float,
        nullable=True
    )
