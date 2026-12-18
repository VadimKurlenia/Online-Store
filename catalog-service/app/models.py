from app.database import Base
from sqlalchemy.orm import Mapped

class Product(Base):
    __tablename__ = "products"

    name: Mapped[str]
    price: Mapped[float]
    description: Mapped[str]
    image: Mapped[str]
    category: Mapped[str]