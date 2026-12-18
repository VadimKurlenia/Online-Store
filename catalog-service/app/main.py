from contextlib import asynccontextmanager
from app.config import settings

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy.orm import Session
from app.database import Base

from app.database import engine, get_db
from app.schemas import ProductBase, ProductRead
from app.repository import ProductRepository

@asynccontextmanager
async def lifespan(_: FastAPI):
    from app.models import Product as ProductModel
    Base.metadata.create_all(bind=engine)
    yield

def create_app() -> FastAPI:
    app = FastAPI(lifespan=lifespan)

    app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins, allow_methods=["*"], allow_headers=["*"], allow_credentials=True)
    return app

app = create_app()

@app.get("/products", response_model=list[ProductRead])
def get_products(db: Session = Depends(get_db)):
    repository = ProductRepository(db=db)
    return repository.get_products()

@app.get("/products/{product_id}", response_model=ProductRead)
def get_product(product_id: str, db: Session = Depends(get_db)):
    repository = ProductRepository(db=db)
    product = repository.get_product_by_id(product_id=product_id)

    if product is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")

    return product

@app.post("/products", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
def create_product(payload: ProductBase, db: Session = Depends(get_db)):
    repository = ProductRepository(db=db)
    return repository.create_product(payload=payload)