from typing import Optional
from pydantic import BaseModel, Field
from datetime import datetime

class HospedeHotelBase(BaseModel):
    user_id: int
    hotel_id: int
    quarto: Optional[str] = None
    check_in: Optional[datetime] = None
    check_out: Optional[datetime] = None

class HospedeHotelCreate(HospedeHotelBase):
    pass

class HospedeHotelResponse(HospedeHotelBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True
