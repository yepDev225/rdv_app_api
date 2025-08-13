from database.models import RdvModel
from sqlalchemy.orm import Session
from schema.rdv_schema import RdvRequest, RdvEditRequest
from sqlalchemy.exc import IntegrityError

def get_rdvs(db: Session):
    return db.query(RdvModel).all()

def get_rdv_by_id(db: Session, rdv_id: int):
    return db.query(RdvModel).filter(RdvModel.id == rdv_id).first()

def create_rdv(db: Session, rdv: RdvRequest):
    exist = db.query(RdvModel).filter(RdvModel.title == rdv.title, RdvModel.date == rdv.date, RdvModel.time == rdv.time).first()
    if exist:
        raise ValueError("Rendez-vous already exists with the same title, date, and time.")
    db_rdv = RdvModel(**rdv.model_dump())
    try:
        db.add(db_rdv)
        db.commit()
        db.refresh(db_rdv)
    except IntegrityError:
        db.rollback()
        raise ValueError("Failed to create rendez-vous due to integrity error.")
    else:
        return db_rdv
    
def update_rdv(db: Session, rdv_id: int, rdv: RdvEditRequest):
    db_rdv = db.query(RdvModel).filter(RdvModel.id == rdv_id).first()
    if not db_rdv:
        raise ValueError("Rendez-vous not found.")
    
    db_rdv.title = rdv.title if rdv.title else db_rdv.title
    db_rdv.description = rdv.description if rdv.description else db_rdv.description
    db_rdv.type = rdv.type if rdv.type else db_rdv.type    
    db_rdv.location = rdv.location if rdv.location else db_rdv.location
    db_rdv.date = rdv.date if rdv.date else db_rdv.date
    db_rdv.time = rdv.time if rdv.time else db_rdv.time
    db_rdv.status = rdv.status if rdv.status else db_rdv.status
    
    try:
        db.add(db_rdv)
        db.commit()
        db.refresh(db_rdv)
    except IntegrityError:
        db.rollback()
        raise ValueError("Failed to update rendez-vous due to integrity error.")
    else:
        return db_rdv

def delete_rdv(db: Session, rdv_id: int):
    db_rdv = db.query(RdvModel).filter(RdvModel.id == rdv_id).first()
    if not db_rdv:
        raise ValueError("Rendez-vous not found.")
    
    try:
        db.delete(db_rdv)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ValueError("Failed to delete rendez-vous due to integrity error.")
    else:
        return {"message": "Rendez-vous deleted successfully."}