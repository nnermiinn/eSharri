
from dataclasses import dataclass

from backend.domain.users.user import User


@dataclass
class LocalProvider(User):
    company_name: str
    service_type: str
    phone_number: str
