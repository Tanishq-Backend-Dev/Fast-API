# To start the server, run the following command in the terminal:
# uvicorn main:app --reload

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import Session as DBSession, engine
import database_models
from sqlalchemy.orm import Session as ORMSession


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

database_models.Base.metadata.create_all(bind = engine)

@app.get("/")
def greet():
    return "Welcome to the server!"

products = [
    Product(id=1,name="Phone",description="Budget Phone",price=99,quantity=10),
    Product(id=2,name="Laptop",description="Gaming Laptop",price=999,quantity=6),
    Product(id=3,name="Tablet",description="Budget Tablet",price=629,quantity=10),
    Product(id=4,name="Monitor",description="Gaming Screen",price=1999,quantity=6)
]

def get_db():
    db = DBSession()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = DBSession()
    count = db.query(database_models.Product).count()
    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
init_db()

@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{id}")
def get_product_by_id(id:int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return "product not found"

@app.post("/products")
def add_product(product : Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id:int,product:Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.add(database_models.Product(**product.model_dump()))
        db.commit()


@app.delete("/products/{id}")
def delete_product(id:int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
