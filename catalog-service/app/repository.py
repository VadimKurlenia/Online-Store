from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models import Product
from app.schemas import ProductBase

class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_products(self):
        query = select(Product).order_by(Product.name)
        return list(self.db.scalars(query).all())

    def get_product_by_id(self, product_id: str):
        product = self.db.get(Product, product_id)
        return product

    def create_product(self, payload: ProductBase):
        product = Product(**payload.model_dump())

        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)

        return product