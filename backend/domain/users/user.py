
from dataclasses import dataclass


@dataclass
class User:
    user_id: int
    full_name: str
    email: str
