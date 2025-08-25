from sqlalchemy import Column, Integer, String, UniqueConstraint
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class product(Base):
    __tablename__="products"
    id = Column(Integer, primary_key=True, autoincrement=False)
    title = Column(String(200))
    image = Column(String(200))

class ProductUser(Base):
    __tablename__="product_user"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    product_id = Column(Integer)

    UniqueConstraint('user_id', 'product_id', name='user_product_unique')