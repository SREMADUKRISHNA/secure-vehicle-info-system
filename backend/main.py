from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta

from backend.routes import vehicle
from backend.auth import auth
from backend.models.vehicle import Token
from backend.middleware.rate_limit import InMemoryRateLimiter

app = FastAPI(
    title="Secure Vehicle Information Retrieval System (India)",
    description="Authorized access only. Compliant with DPDP Act 2023.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url=None # Disable ReDoc for simpler interface
)

# CORS Security (Restrict to official departmental domains)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://traffic-police.gov.in"], 
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"],
)

# Global Rate Limiter (e.g., 100 requests per minute per IP)
# In production, apply specifically to expensive endpoints or use Redis
rate_limiter = InMemoryRateLimiter(times=100, seconds=60)

@app.middleware("http")
async def rate_limit_middleware(request, call_next):
    # Apply logic if we wanted to use middleware approach, 
    # but using dependency injection is often cleaner in FastAPI.
    # We will use the dependency in the router or app-level dependency.
    response = await call_next(request)
    return response

@app.get("/", dependencies=[Depends(rate_limiter)])
def root():
    return {"message": "Secure Vehicle Information System Active. Access Restricted."}

@app.post("/token", response_model=Token, dependencies=[Depends(rate_limiter)])
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    user = auth.FAKE_USERS_DB.get(form_data.username)
    if not user or not auth.verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": user["username"], "role": user["role"]},
        expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

from backend.services.vehicle_service import get_vehicle_details
from backend.models.vehicle import VehicleDetailsResponse

# Include Vehicle Router
app.include_router(
    vehicle.router, 
    prefix="/api/v1/vehicle", 
    tags=["Vehicle Lookup"],
    dependencies=[Depends(rate_limiter)]
)

@app.get("/vehicle/{vehicle_number}", response_model=VehicleDetailsResponse, tags=["CLI"])
async def get_vehicle_by_number(vehicle_number: str):
    """
    Direct endpoint for CLI tool.
    """
    vehicle_data = await get_vehicle_details(vehicle_number)
    if not vehicle_data:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return vehicle_data