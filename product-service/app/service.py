from sqlalchemy.orm import Session
from app.model import ProductDB, ProductCreate

def get_all_products(db: Session):
    return db.query(ProductDB).all()

def get_product_by_id(product_id: int, db: Session):
    return db.query(ProductDB).filter(ProductDB.id == product_id).first()

def add_product(product: ProductCreate, db: Session):
    db_product = ProductDB(
        name=product.name,
        description=product.description,
        price=product.price,
        stock=product.stock,
        category=product.category,
        image_url=product.image_url
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product