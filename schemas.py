from pydantic import BaseModel, Field
from datetime import datetime
import pytz

class ParkingSlotCreate(BaseModel):
    slot_code: str = Field(..., example="P-B-02")
    zone_name: str = Field(..., min_length=3, example="Khu vực xe 7 chỗ")
    max_weight: int = Field(..., gt=0, example=4000)

def standard_response(status_code: int, message: str, data=None, error=None, path=""):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.now(pytz.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    }