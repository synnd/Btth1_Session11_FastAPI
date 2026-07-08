from pydantic import BaseModel ,Field 
from fastapi import HTTPException, Request
from typing import Any , Optional
from datetime import datetime

class BaseResponse(BaseModel):
    status_code: int
    message: str
    data: Optional[Any] = None
    error : Optional[Any] = None
    timestamp :  str
    path: str  

def create_response(request : Request, status_code: int, message: str, data = None, error = None):
    return BaseResponse(
        status_code= status_code,
        message= message,
        data= data,
        error= error,
        timestamp= datetime.now().isoformat(),
        path= request.url.path
    )


class CreateParkingSlots(BaseModel):
    slot_code: str = Field(..., min_length=1, max_length=50)
    zone_name: str = Field(..., min_length=3, max_length=255)
    max_weight: int = Field(..., gt=0)
    is_available: bool = True
    