# app/domain/models.py
from pydantic import BaseModel
from typing import Optional

class CallerProfile(BaseModel):
    name: Optional[str] = None
    vehicle_make: Optional[str] = None
    annual_mileage: Optional[str] = None
    needs_zero_depreciation: Optional[bool] = None

class SessionRecord(BaseModel):
    session_id: str
    transcript: list[dict]
    final_recommendation: Optional[str] = None