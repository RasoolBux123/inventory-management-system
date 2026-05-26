from sqlalchemy import Column, Integer, String, Numeric, ForeignKey, TIMESTAMP
from database import Base
from datetime import datetime

class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True)
    product_name = Column(String)
    category = Column(String)
    price = Column(Numeric)
    stock_quantity = Column(Integer)


class Sale(Base):
    __tablename__ = "sales"

    sale_id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("products.product_id", ondelete="CASCADE"))
    quantity_sold = Column(Integer)
    total_amount = Column(Numeric)
    sale_datetime = Column(TIMESTAMP, default=datetime.utcnow)