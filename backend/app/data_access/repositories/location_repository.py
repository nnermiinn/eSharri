
from sqlalchemy.orm import Session

from app.data_access.models.location_model import LocationModel
from app.domain.entities.location import Location


class LocationRepository:

    def __init__(self, db: Session):
        self.db = db

    def save(self, location: Location):
        db_location = LocationModel(
            location_id=location.location_id,
            village=location.village,
            address=location.address,
            latitude=location.latitude,
            longitude=location.longitude
        )

        self.db.add(db_location)
        self.db.commit()
        self.db.refresh(db_location)

        return self._to_entity(db_location)

    def find_by_id(self, location_id: int):
        db_location = self.db.query(LocationModel).filter(
            LocationModel.location_id == location_id
        ).first()

        if db_location is None:
            return None

        return self._to_entity(db_location)

    def find_all(self):
        locations = self.db.query(LocationModel).all()

        return [
            self._to_entity(location)
            for location in locations
        ]

    def delete(self, location_id: int):
        location = self.db.query(LocationModel).filter(
            LocationModel.location_id == location_id
        ).first()

        if location is None:
            return False

        self.db.delete(location)
        self.db.commit()

        return True

    @staticmethod
    def _to_entity(db_location):
        return Location(
            location_id=db_location.location_id,
            village=db_location.village,
            address=db_location.address,
            latitude=db_location.latitude,
            longitude=db_location.longitude
        )
