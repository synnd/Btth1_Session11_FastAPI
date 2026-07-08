from sqlalchemy import Integer , String, Boolean, Column
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class ParkingSlotsModel(Base):
    __tablename__ ='parking_slots'
    id = Column(Integer, primary_key=True, autoincrement=True)
    slot_code = Column(String(50), nullable=False, unique=True)
    zone_name=  Column(String(255),  nullable= False)
    max_weight = Column(Integer , nullable=False)
    is_available = Column(Boolean , default= True ,nullable=False)