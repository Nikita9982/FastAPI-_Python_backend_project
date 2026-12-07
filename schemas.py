from decimal import Decimal
from pydantic import BaseModel, ConfigDict

class CategoryCreate(BaseModel):
    name: str
    
class CategoryOut(CategoryCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)
    
class ProductCreate(BaseModel):
    name:str
    description:str | None = None
    price : Decimal
    stock: int = 0
    category_id :int
    
class ProductOut(ProductCreate):
    id : int
    model_config = ConfigDict(from_attributes=True)