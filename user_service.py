from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from models import ParkingSlotModel
from schemas import ParkingSlotCreate, standard_response
from fastapi.responses import JSONResponse

def create_slot_logic(db: Session, slot_in: ParkingSlotCreate, path: str):
    new_slot = ParkingSlotModel(
        slot_code=slot_in.slot_code,
        zone_name=slot_in.zone_name,
        max_weight=slot_in.max_weight
    )
    try:
        db.add(new_slot)
        db.commit()
        db.refresh(new_slot)
        data = {k: v for k, v in new_slot.__dict__.items() if k != "_sa_instance_state"}
        return JSONResponse(
            status_code=201,
            content=standard_response(201, "Thêm vị trí đỗ xe thành công", data, None, path)
        )
    except IntegrityError:
        db.rollback()
        return JSONResponse(
            status_code=400,
            content=standard_response(400, "Mã vị trí đỗ đã tồn tại", None, "Bad Request", path)
        )
    except Exception as e:
        db.rollback()
        return JSONResponse(
            status_code=500,
            content=standard_response(500, "Lỗi máy chủ", None, str(e), path)
        )

def get_all_slots_logic(db: Session, path: str):
    slots = db.query(ParkingSlotModel).all()
    data_list = [{k: v for k, v in s.__dict__.items() if k != "_sa_instance_state"} for s in slots]
    return JSONResponse(
        status_code=200,
        content=standard_response(200, "Lấy danh sách thành công", data_list, None, path)
    )

def get_slot_detail_logic(db: Session, slot_id: int, path: str):
    slot = db.query(ParkingSlotModel).filter(ParkingSlotModel.id == slot_id).first()
    if not slot:
        return JSONResponse(
            status_code=404,
            content=standard_response(404, "Parking slot not found", None, "Not Found", path)
        )
    data = {k: v for k, v in slot.__dict__.items() if k != "_sa_instance_state"}
    return JSONResponse(
        status_code=200,
        content=standard_response(200, "Thành công", data, None, path)
    )