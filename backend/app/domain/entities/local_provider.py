from dataclasses import dataclass


@dataclass
class LocalProvider:
    user_id: int
    first_name: str
    last_name: str
    email: str
    company_name: str
    service_type: str
    phone_number: str

    def __post_init__(self):
        if self.user_id <= 0:
            raise ValueError("ID duhet të jetë pozitive.")

        if not self.first_name.strip():
            raise ValueError("Emri nuk mund të jetë bosh.")

        if not self.last_name.strip():
            raise ValueError("Mbiemri nuk mund të jetë bosh.")

        if "@" not in self.email:
            raise ValueError("Email adresa nuk është valide.")

        if not self.company_name.strip():
            raise ValueError("Emri i kompanisë nuk mund të jetë bosh.")

        if not self.service_type.strip():
            raise ValueError("Lloji i shërbimit nuk mund të jetë bosh.")

        if not self.phone_number.strip():
            raise ValueError("Numri i telefonit nuk mund të jetë bosh.")