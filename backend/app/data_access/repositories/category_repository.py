
from sqlalchemy.orm import Session

from app.data_access.models.problem_category_model import ProblemCategoryModel
from app.domain.entities.problem_category import ProblemCategory


class CategoryRepository:

    def __init__(self, db: Session):
        self.db = db

    def save(self, category: ProblemCategory):
        db_category = ProblemCategoryModel(
            category_id=category.category_id,
            name=category.name,
            description=category.description
        )

        self.db.add(db_category)
        self.db.commit()
        self.db.refresh(db_category)

        return self._to_entity(db_category)

    def find_by_id(self, category_id: int):
        db_category = self.db.query(ProblemCategoryModel).filter(
            ProblemCategoryModel.category_id == category_id
        ).first()

        if db_category is None:
            return None

        return self._to_entity(db_category)

    def find_all(self):
        categories = self.db.query(ProblemCategoryModel).all()

        return [
            self._to_entity(category)
            for category in categories
        ]

    def delete(self, category_id: int):
        category = self.db.query(ProblemCategoryModel).filter(
            ProblemCategoryModel.category_id == category_id
        ).first()

        if category is None:
            return False

        self.db.delete(category)
        self.db.commit()

        return True

    @staticmethod
    def _to_entity(db_category):
        return ProblemCategory(
            category_id=db_category.category_id,
            name=db_category.name,
            description=db_category.description
        )
