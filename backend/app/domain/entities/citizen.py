
from dataclasses import dataclass


@dataclass
class Citizen:
    user_id: int
    first_name: str
    last_name: str
    email: str

    def __post_init__(self):
        if self.user_id <= 0:
            raise ValueError("ID e qytetarit duhet të jetë pozitive.")

        if not self.first_name.strip():
            raise ValueError("Emri nuk mund të jetë bosh.")

        if not self.last_name.strip():
            raise ValueError("Mbiemri nuk mund të jetë bosh.")

        if "@" not in self.email:
            raise ValueError("Email adresa nuk është valide.")
