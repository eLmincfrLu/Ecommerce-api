from fastapi import FastAPI

from database import Base, engine

from routers import users
from routers import products
from routers import orders

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-Commerce API",
    version="1.0"
)

app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)


@app.get("/")
def home():
    return {
        "message": "API is working"
    }