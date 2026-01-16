from fastapi import HTTPException, status
from backend.models.vehicle import VehicleDetailsResponse
from datetime import datetime

class MockVahanService:
    """
    Simulates fetching data from the Parivahan (Vahan) API.
    Strictly returns MOCK data. No real scraping.
    """
    
    @staticmethod
    def fetch_vehicle_details(reg_number: str) -> VehicleDetailsResponse:
        # Normalize
        reg_number = reg_number.upper().replace(" ", "")
        
        # Simulate database lookup or external API call
        # Mock logic based on registration number characteristics
        
        if reg_number == "KA01MH2020":
            return VehicleDetailsResponse(
                registration_number=reg_number,
                vehicle_type="LMV (Light Motor Vehicle)",
                registration_status="ACTIVE",
                rto_name="KORAMANGALA RTO, BANGALORE",
                registration_year=2020,
                masked_owner_name="R***** K****",
                timestamp=datetime.utcnow()
            )
        elif reg_number == "TN37AB1234":
            return VehicleDetailsResponse(
                registration_number=reg_number,
                vehicle_type="MCWG (Motor Cycle with Gear)",
                registration_status="ACTIVE",
                rto_name="COIMBATORE SOUTH RTO",
                registration_year=2018,
                masked_owner_name="S***** M****",
                timestamp=datetime.utcnow()
            )
        elif reg_number == "DL8CAF5031":
             return VehicleDetailsResponse(
                registration_number=reg_number,
                vehicle_type="LMV - ELECTRIC",
                registration_status="ACTIVE",
                rto_name="WAZIRPUR RTO, DELHI",
                registration_year=2022,
                masked_owner_name="A***** G****",
                timestamp=datetime.utcnow()
            )
        else:
            # Generic Mock for other valid formats
            return VehicleDetailsResponse(
                registration_number=reg_number,
                vehicle_type="LMV",
                registration_status="ACTIVE",
                rto_name="MOCK RTO INDIA",
                registration_year=2021,
                masked_owner_name="X***** Y****",
                timestamp=datetime.utcnow()
            )
