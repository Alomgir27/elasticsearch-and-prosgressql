from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from contextlib import asynccontextmanager
import models
import search

@asynccontextmanager
async def lifespan(app: FastAPI):
    models.init_db()
    search.init_elasticsearch()
    yield

app = FastAPI(title="Product Search API - Learn PostgreSQL & Elasticsearch", lifespan=lifespan)

class ProductCreate(BaseModel):
    name: str
    description: str
    category: str
    price: float
    brand: Optional[str] = None

class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    category: str
    price: float
    brand: Optional[str]

@app.post("/products", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(models.get_db)):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    
    product_data = {
        "id": db_product.id,
        "name": db_product.name,
        "description": db_product.description,
        "category": db_product.category,
        "price": db_product.price,
        "brand": db_product.brand
    }
    search.index_product(product_data)
    
    return db_product

@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(models.get_db)):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.get("/products")
def list_products(db: Session = Depends(models.get_db)):
    products = db.query(models.Product).all()
    return products

@app.get("/search")
def search_products_endpoint(q: str, category: Optional[str] = None):
    results = search.search_products(q, category)
    return {"query": q, "results": results}

@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(models.get_db)):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db.delete(product)
    db.commit()
    search.delete_product_from_es(product_id)
    
    return {"message": "Product deleted"}

