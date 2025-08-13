from datetime import datetime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, DateTime, Date, Time, Enum as sqlEnum
from schema.rdv_schema import RdvStatus, RdvType 

Base = declarative_base()
class RdvModel(Base):
    __tablename__ = "rdvs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(50), index=True, nullable=False)
    description = Column(String(200), nullable=False)
    type = Column( sqlEnum(RdvType), nullable=False)
    location = Column(String(100), nullable=False)
    date = Column(Date, nullable=False)
    time = Column(Time, nullable=False)
    status = Column(sqlEnum(RdvStatus), default=RdvStatus.EN_ATTENTE, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
