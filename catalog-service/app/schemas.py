from pydantic import BaseModel, ConfigDict

class Product(BaseModel):
    name: str
    price: float
    description: str
    image: str
    category: str

    model_config = ConfigDict(from_attributes=True)