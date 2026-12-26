
from dataclasses import dataclass

from backend.domain.users.user import User


@dataclass
class Citizen(User):
    phone_number: str
