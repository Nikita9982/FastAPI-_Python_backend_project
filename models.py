from sqlalchemy import Column,Integer,String,Text,Numeric,ForeignKey
from database import Base
from sqlalchemy.orm import relationship

#Ecoomerstables
class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    products = relationship("Product", back_populates="category")

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)
    price = Column(Numeric(10, 2), nullable=False)
    stock = Column(Integer, nullable=False, default=0)
    category_id = Column(Integer, ForeignKey("categories.id"))

    category = relationship("Category", back_populates="products")
    
class Users(Base):
    __tablename__ = "Emp_users"
    
    id = Column(Integer,primary_key=True,index=True)
    name = Column(String(200),nullable=False)
    email = Column(String(250), nullable= False,unique= True)
    hashed_password = Column(String(255),nullable=False)
    role = Column(String(20),nullable=False,default="customer")
    