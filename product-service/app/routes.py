from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.model import ProductCreate, ProductOut
from app import service
from app.database import get_db
from typing import List

router = APIRouter()

@router.get("/products", response_model=List[ProductOut])
def get_products(db: Session = Depends(get_db)):
    return service.get_all_products(db)

@router.get("/products/{product_id}", response_model=ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = service.get_product_by_id(product_id, db)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.post("/products", response_model=ProductOut)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    return service.add_product(product, db)