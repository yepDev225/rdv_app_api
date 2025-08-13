from pydantic import BaseModel, Field
from datetime import date as Date, time as Time, datetime
from typing import Optional
from enum import Enum   

class RdvStatus(str, Enum):
    EN_ATTENTE = "en attente"
    CONFIRME = "confirmé"
    ANNULE = "annulé"
    TERMINE = "terminé"

class RdvType(str, Enum):
    MEETING = "meeting"
    CONSULTATION = "consultation"
    APPEL = "appel"
    AUTRE = "autre"

    @classmethod
    def get_types(cls):
        return [t.value for t in cls]

class RdvRequest(BaseModel):
    title : str = Field(max_length=50, min_length=1)
    description: str = Field( max_length=200, min_length=1)
    type : RdvType
    location : str = Field(max_length=100, min_length=1)
    date: Date 
    time: Time
    
class RdvResponse(BaseModel):
    id: int
    title : str = Field(max_length=50, min_length=1)
    description: str = Field( max_length=200, min_length=1)
    type : RdvType
    location : str = Field(max_length=100, min_length=1)
    date: Date 
    time: Time
    status: RdvStatus
    created_at: datetime


class RdvEditRequest(BaseModel):
    title: Optional[str] = Field(None, max_length=50, min_length=1)
    description: Optional[str] = Field(None, max_length=200, min_length=1)
    type: Optional[RdvType] = None
    location: Optional[str] = Field(None, max_length=100, min_length=1)
    date: Optional[Date] = None
    time: Optional[Time] = None
    status: Optional[RdvStatus] = RdvStatus.EN_ATTENTE
