from sqlalchemy import Column , Integer , Boolean , DateTime , String ,NUMERIC
from database import Base
from sqlalchemy import func

class Product(Base):
     __tablename__= "product"

     product_id = Column(Integer, primary_key=True, index=True)
     Product_name = Column(String(100), nullable=False)
     description = Column(String(100))
     price = Column(NUMERIC(10,2))
     stock = Column(Integer, default=0)
     is_active = Column(Boolean, default=True)
     created_at =  Column(DateTime(timezone=True), server_default =func.now())


