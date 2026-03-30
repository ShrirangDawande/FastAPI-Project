from fastapi import Depends, FastAPI 
from model import Products
from database import session,engine,get_db
# from database_models import Products
from sqlalchemy.orm import Session
import database_models
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_methods = ["*"]
)
database_models.Base.metadata.create_all(bind=engine)

#to get all producrs
@app.get("/products")
def get_all_products(db:Session = Depends(get_db)):
    database_data = db.query(database_models.Products).all()
    return database_data

#to get specific products
@app.get("/products/{id}")
def get_product(id:int,db:Session = Depends(get_db)):
    db_product = db.query(database_models.Products).filter(database_models.Products.id == id).first()
    if db_product:
        return db_product
    return "product not found"

#to post the product
@app.post("/products")
def post_product(product:Products,db:Session = Depends(get_db)):
    db.add(database_models.Products(**product.model_dump()))
    db.commit()
    return product

#to update the product
@app.put("/products/{id}")
def update_product(id:int, product:Products,db:Session = Depends(get_db)):
    db_product = db.query(database_models.Products).filter(database_models.Products.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.price
        db.commit()
        return "product uppdated"
    else:
        return "product not found"

@app.delete("/products/{id}")
def delete_product(id:int,product:Products,db:Session = Depends(get_db)):
    db_product = db.query(database_models.Products).filter(database_models.Products.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product deleted"
    else:
        return "product not found"