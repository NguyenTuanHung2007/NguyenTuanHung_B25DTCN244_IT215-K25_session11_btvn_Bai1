from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session
from database import get_db, engine, Base
import schemas
import user_service

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Parking Slot Management System")

@app.post("/parking-slots")
def create_parking_slot(request: Request, slot_in: schemas.ParkingSlotCreate, db: Session = Depends(get_db)):
    return user_service.create_slot_logic(db, slot_in, request.url.path)

@app.get("/parking-slots")
def get_all_slots(request: Request, db: Session = Depends(get_db)):
    return user_service.get_all_slots_logic(db, request.url.path)

@app.get("/parking-slots/{slot_id}")
def get_slot_detail(slot_id: int, request: Request, db: Session = Depends(get_db)):
    return user_service.get_slot_detail_logic(db, slot_id, request.url.path)