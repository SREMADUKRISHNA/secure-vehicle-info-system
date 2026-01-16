from fastapi import APIRouter, Depends, HTTPException, status
from backend.models.vehicle import VehicleQuery, VehicleDetailsResponse, TokenData
from backend.services.vehicle_service import get_vehicle_details
from backend.auth.auth import get_current_user
from backend.middleware.rbac import RoleChecker
from backend.utils.logger import audit_logger

router = APIRouter()

# Only authorized roles can search
allowed_roles = ["TRAFFIC_CONSTABLE", "INSPECTOR", "SP"]

@router.post("/search", response_model=VehicleDetailsResponse)
async def search_vehicle(
    query: VehicleQuery,
    current_user: TokenData = Depends(get_current_user),
    _ = Depends(RoleChecker(allowed_roles))
):
    """
    Search for vehicle details using Registration Number.
    - Validates format (Indian RTO)
    - Checks User Role
    - Logs the access
    """
    reg_number = query.registration_number
    
    # Audit Log: Attempt
    audit_logger.log_access(
        officer_id=current_user.username,
        action="VEHICLE_SEARCH",
        resource=reg_number,
        status="ATTEMPT"
    )

    vehicle_data = await get_vehicle_details(reg_number)
    
    if not vehicle_data:
        # Audit Log: Not Found
        audit_logger.log_access(
            officer_id=current_user.username,
            action="VEHICLE_SEARCH",
            resource=reg_number,
            status="NOT_FOUND"
        )
        raise HTTPException(status_code=404, detail="Vehicle not found in National Registry")

    # Audit Log: Success
    audit_logger.log_access(
        officer_id=current_user.username,
        action="VEHICLE_SEARCH",
        resource=reg_number,
        status="SUCCESS",
        metadata={"rto": vehicle_data.rto_name}
    )
    
    return vehicle_data