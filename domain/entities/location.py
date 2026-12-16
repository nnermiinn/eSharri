
from dataclasses import dataclass


@dataclass
class Location:
    location_id: int
    village: str
    address: str
    latitude: float | None = None
    longitude: float | None = None

    def __post_init__(self):
        if self.location_id <= 0:
            raise ValueError("ID e lokacionit duhet të jetë pozitive.")

        if not self.village.strip():
            raise ValueError("Emri i fshatit nuk mund të jetë bosh.")

        if not self.address.strip():
            raise ValueError("Adresa nuk mund të jetë bosh.")

        if self.latitude is not None and not -90 <= self.latitude <= 90:
            raise ValueError("Latitude nuk është valide.")

        if self.longitude is not None and not -180 <= self.longitude <= 180:
            raise ValueError("Longitude nuk është valide.")
