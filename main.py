from typing import List
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import session
import database_models
from sqlalchemy.orm import Session
from models import Product
from db import engine,SessionLocal
app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return"Hello World"

products=[
    Product(id=1,name="Biscuits",description="Sugar Free Biscuits",price=59,quantity=30),
    Product(id=2,name="Shampoo",description="Herbal Green ",price=120,quantity=80),
    Product(id=3,name="Phone",description="Z fold",price=999,quantity=40),
    Product(id=4,name="Daal",description="For protein",price=89,quantity=20)
]

def dbInit():
    db = SessionLocal()
    count = db.query(database_models.Product).count()

    if count==0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()


dbInit()

def getDB():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/product", response_model=List[Product])
def getAllProducts(db: Session=Depends(getDB)):
    dbProducts = db.query(database_models.Product).all()
    return dbProducts

@app.get("/product/{id}", response_model=Product)
def getProductById(id:int,db: Session=Depends(getDB)):
    dbProducts = db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if dbProducts:
        return dbProducts
    return "Product not found"

@app.post("/addproduct")
def addProducts(product: Product,db: Session=Depends(getDB)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return "Product added successfully:", product

@app.put("/product")
def updateProduct(id:int,product: Product,db: Session=Depends(getDB)):
    dbProducts=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if dbProducts:
        dbProducts.name=product.name
        dbProducts.description=product.description
        dbProducts.price=product.price
        dbProducts.quantity=product.quantity
        db.commit()
    else:
        return "Product not found"

    return "Product Updated"

@app.delete("/product")
def deleteProductById(id:int,db: Session=Depends(getDB)):
    dbProducts=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if dbProducts:
        db.delete(dbProducts)
        db.commit()
        return "Product deleted:", dbProducts
    else:
        return "No product found"