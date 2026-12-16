from contextlib import asynccontextmanager

from sqlalchemy import select
from app.config import get_settings

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy.orm import Session
from app.models import Base

from app.database import engine, get_db
from app.schemas import Product

@asynccontextmanager
async def lifespan(_: FastAPI):
    from app.models import Product as ProductModel
    Base.metadata.create_all(bind=engine)
    yield

def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(lifespan=lifespan)

    app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins, allow_methods=["*"], allow_headers=["*"], allow_credentials=True)
    return app

app = create_app()

@app.get("", response_model=list[Product])
def get_products(db: Session = Depends(get_db)):
    query = select(Product).order_by(Product.name)
    return list(db.scalars(query).all())

@app.get("/{product_id}", response_model=Product)
def get_products(product_id: str, db: Session = Depends(get_db)):
    product = db.get(Product, product_id)

    if product is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product is not found")

    return product

@app.post("", response_model=Product, status_code=status.HTTP_201_CREATED)
def create_product(payload: Product, db: Session = Depends(get_db)):
    product = Product(**payload.model_dump())
    
    db.add(product)
    db.commit()
    db.refresh(product)

    return product