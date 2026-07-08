from fastapi import FastAPI, status, HTTPException,Depends,Request
from sqlalchemy.orm import Session 
from sqlalchemy import text
from database import get_db,engine
from service import get_all_parking_slots_service,create_parking_slots_service,get_parking_slot_by_id_service
from schemy import create_response,CreateParkingSlots
from response import register_exception_handlers 
from model import Base
from fastapi.encoders import jsonable_encoder
app = FastAPI()

Base.metadata.create_all(engine)
register_exception_handlers(app)

@app.get('/test-connection')
def test_connect(db: Session = Depends(get_db)):
    try:
        db.execute(text("select 1"))
        return {
            'message': 'Success!!!'
        }
    except Exception as e: 
        return{
            'message':f'Failed : {e}'
        }

@app.get('/parking-slots')
def get_all_parking_slots(req:Request, db: Session=Depends(get_db)):
    parking_slots = get_all_parking_slots_service(db)
    return create_response(req,status.HTTP_200_OK, 'Lấy danh sách thành công', data= parking_slots)

@app.post('/parking-slots',status_code=status.HTTP_201_CREATED)
def create_parking_slot(req: Request, new_slot : CreateParkingSlots,db: Session=Depends(get_db) ):
    new_parking_slot = create_parking_slots_service(new_slot,db)
    return create_response(req,status.HTTP_201_CREATED, 'Thêm thành công', data= (new_parking_slot))

@app.get('/parking-slots/{slot_id}')
def get_parking_slot_by_id(req: Request, slot_id, db: Session=Depends(get_db) ):
    found_parking_slot = get_parking_slot_by_id_service(slot_id,db)
    return create_response(req, status.HTTP_200_OK,'Tìm thấy mã đỗ xe', data=found_parking_slot)