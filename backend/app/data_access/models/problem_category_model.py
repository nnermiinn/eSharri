
from sqlalchemy import Column, Integer, String, Text

from app.data_access.connection import Base


class ProblemCategoryModel(Base):
    __tablename__ = "problem_categories"

    category_id = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    name = Column(
        String(100),
        nullable=False,
        unique=True
    )

    description = Column(
        Text,
        nullable=False
    )
