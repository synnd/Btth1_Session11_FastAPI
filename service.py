from sqlalchemy.orm import Session
from fastapi import HTTPException,status,Request
from model import ParkingSlotsModel
from schemy import CreateParkingSlots, create_response
from fastapi.encoders import jsonable_encoder
def get_all_parking_slots_service(db :Session):
    all_parking_slots = db.query(ParkingSlotsModel).all()
    return all_parking_slots

def create_parking_slots_service(parking_slots : CreateParkingSlots, db :Session):
    check_slot_code = db.query(ParkingSlotsModel).filter(parking_slots.slot_code == ParkingSlotsModel.slot_code).first()
    if check_slot_code is not None:
        raise HTTPException(status.HTTP_400_BAD_REQUEST,'Mã đỗ xe đã tồn tại!!')
    
    try : 
        new_slot = ParkingSlotsModel(**parking_slots.model_dump())
        db.add(new_slot)
        db.commit()
        db.refresh(new_slot)
        return jsonable_encoder(new_slot)
    except Exception as e:
        db.rollback()
    
    
def get_parking_slot_by_id_service(id, db:Session):
    check_slot_code = db.query(ParkingSlotsModel).filter(id == ParkingSlotsModel.slot_code).first()
    if check_slot_code is  None:
        raise HTTPException(status.HTTP_400_BAD_REQUEST,'Mã đỗ xe không tồn tại!!')
    
    return jsonable_encoder(check_slot_code)