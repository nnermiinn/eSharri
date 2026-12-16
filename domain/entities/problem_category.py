
from dataclasses import dataclass


@dataclass
class ProblemCategory:
    category_id: int
    name: str
    description: str

    def __post_init__(self):
        if self.category_id <= 0:
            raise ValueError("ID e kategorisë duhet të jetë pozitive.")

        if not self.name.strip():
            raise ValueError("Emri i kategorisë nuk mund të jetë bosh.")

        if not self.description.strip():
            raise ValueError("Përshkrimi i kategorisë nuk mund të jetë bosh.")
