from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime
from backend.utils.validators import validate_indian_registration_number

class VehicleQuery(BaseModel):
    registration_number: str = Field(..., description="Indian Vehicle Registration Number (e.g., TN37AB1234)", examples=["KA01MH2020"])

    @field_validator('registration_number')
    @classmethod
    def validate_reg_number(cls, v):
        if not validate_indian_registration_number(v):
             raise ValueError('Invalid Indian Vehicle Registration Number format. Expected format like TN37AB1234 or 22BH1234AA.')
        return v.upper().replace(" ", "")

class VehicleDetailsResponse(BaseModel):
    registration_number: str
    vehicle_type: str
    registration_status: str
    rto_name: str
    registration_year: int
    masked_owner_name: str
    data_source: str = "MOCK_PARIVAHAN_API"
    timestamp: datetime

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None
    role: Optional[str] = None