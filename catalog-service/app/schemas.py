from pydantic import BaseModel, ConfigDict, Field

class ProductBase(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(gt=0)
    description: str
    image: str
    category: str

class ProductRead(ProductBase):
    id: str
    model_config = ConfigDict(from_attributes=True)