
from dataclasses import dataclass


@dataclass
class Location:
    location_id: int
    village: str
    area_description: str
