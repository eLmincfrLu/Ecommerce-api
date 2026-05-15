from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    email: str
    password: str


class ProductCreate(BaseModel):
    name: str
    description: str
    price: float
    stock: int


class OrderCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int