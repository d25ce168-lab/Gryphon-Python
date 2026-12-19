import os
from contextlib import asynccontextmanager
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Literal
from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Float,
    select
)

from sqlalchemy.orm import sessionmaker, declarative_base, Session

# DATABASE CONFIGURATION    
load_dotenv()  # Load environment variables from .env file
DATABASE_URL = (
    f"mysql+pymysql://{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# DATABASE MODEL
class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    category = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, default=0)
    description = Column(String(500), nullable=True)  

# PYDANTIC SCHEMAS
class ProductCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str 
    category: str 
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    description: str | None = None

class ProductUpdate(BaseModel):
    name: str | None = None
    category: str | None = None
    price: float | None = Field(gt=0, default=None)
    quantity: int | None = Field(ge=0, default=None)
    description: str | None = None

class Stockupdate(BaseModel):
    quantity: int = Field(gt=0)

class ProductResponse(BaseModel):
    id: int
    name: str
    category: str
    price: float
    quantity: int   
    description: str | None 
    model_config = ConfigDict(from_attributes=True)

# DATABASE DEPENDENCY
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# APPLICATION STARTUP
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables if they don't exist 
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan, title="Inventory Management API", version="1.0.0")

# HOME
def home():
    return {
        "message": "Welcome to Inventory Management System",
        "status": "Running"
    }

@app.get("/")
def root():
    return home()

@app.post("/products", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    new_product = Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

# GET ALL PRODUCTS
@app.get("/products", response_model=List[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return db.scalars(select(Product)).all()

# SEARCH PRODUCTS
@app.get("/products/search", response_model=List[ProductResponse])
def search_products(category: str | None = None, name: str | None = None, db: Session = Depends(get_db)):
    query = select(Product)
    if category:
        query = query.where(Product.category.ilike(f"%{category}%"))
    if name:
        query = query.where(Product.name.ilike(f"%{name}%"))
    return db.scalars(query).all()  

# GET PRODUCT BY ID

@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

# UPDATE PRODUCT
@app.put("/products/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product_update: ProductUpdate, db: Session = Depends(get_db)):
    product = db.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    for key, value in product_update.model_dump(exclude_unset=True).items():
        setattr(product, key, value)
    
    db.commit()
    db.refresh(product)
    return product

# DELETE PRODUCT
@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db.delete(product)
    db.commit()
    return {"message": "Product deleted successfully"}


 