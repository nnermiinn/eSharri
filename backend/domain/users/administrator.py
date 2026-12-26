
from dataclasses import dataclass

from backend.domain.users.user import User


@dataclass
class Administrator(User):
    position: str
