from typing import Optional
from datetime import datetime
from backend.models.vehicle import VehicleDetailsResponse

# Mock Database
MOCK_VEHICLE_DB = {
    "TN37AB1234": {
        "vehicle_type": "LMV (Car)",
        "registration_status": "ACTIVE",
        "rto_name": "COIMBATORE SOUTH",
        "registration_year": 2019,
        "owner_name": "RAVI KUMAR SHARMA"
    },
    "KA01MH2020": {
        "vehicle_type": "MCWG (Bike)",
        "registration_status": "ACTIVE",
        "rto_name": "BANGALORE CENTRAL",
        "registration_year": 2020,
        "owner_name": "ANITA DESAI"
    },
    "DL01CA9999": {
        "vehicle_type": "HMV (Truck)",
        "registration_status": "EXPIRED",
        "rto_name": "DELHI NORTH",
        "registration_year": 2005,
        "owner_name": "VIKRAM SINGH"
    },
    "MH02CB1111": {
        "vehicle_type": "LMV (SUV)",
        "registration_status": "BLACKLISTED",
        "rto_name": "MUMBAI WEST",
        "registration_year": 2021,
        "owner_name": "SURESH PATIL"
    }
}

def mask_name(name: str) -> str:
    """Masks name except first 2 and last 1 character. e.g. RAVI -> RA*I"""
    if not name or len(name) <= 3:
        return name
    return name[:2] + "*" * (len(name) - 3) + name[-1]

async def get_vehicle_details(reg_number: str) -> Optional[VehicleDetailsResponse]:
    """
    Simulates fetching data from National Registry (Vahan).
    """
    data = MOCK_VEHICLE_DB.get(reg_number)
    
    if not data:
        # Simulate not found
        return None
        
    return VehicleDetailsResponse(
        registration_number=reg_number,
        vehicle_type=data["vehicle_type"],
        registration_status=data["registration_status"],
        rto_name=data["rto_name"],
        registration_year=data["registration_year"],
        masked_owner_name=mask_name(data["owner_name"]),
        timestamp=datetime.utcnow()
    )
