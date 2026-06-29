from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import redis
import time
import math
from sqlalchemy import create_engine, Column, String, Float, Integer, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime
import os

app = FastAPI(title="Dynamic Pricing Engine MVP - Odisha Edition")

# --- Redis Setup ---
try:
    r = redis.Redis(host='localhost', port=6379, decode_responses=True)
    r.ping()
except redis.ConnectionError:
    print("Redis connection failed.")

# --- Relational Database Setup ---
DATABASE_URL = "sqlite:///./historical_pricing.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class HistoricalTrip(Base):
    __tablename__ = "historical_trips"
    id = Column(Integer, primary_key=True, index=True)
    rider_id = Column(String, index=True)
    zone_id = Column(String)
    place_name = Column(String)  # 📍 New column for neighborhood name
    distance_km = Column(Float)
    demand_count = Column(Integer)
    supply_count = Column(Integer)
    surge_multiplier = Column(Float)
    total_fare = Column(Float)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

Base.metadata.create_all(bind=engine)

# --- Pydantic Schemas ---
class DriverLocation(BaseModel):
    driver_id: str
    latitude: float
    longitude: float

class QuoteRequest(BaseModel):
    rider_id: str
    pickup_latitude: float
    pickup_longitude: float
    dropoff_latitude: float
    dropoff_longitude: float

class BookRideRequest(BaseModel):
    rider_id: str
    zone_id: str
    place_name: str  # 📍 Added field
    distance_km: float
    demand_count: int
    supply_count: int
    surge_multiplier: float
    total_fare: float

# --- Helper Functions ---
def get_place_name(lat, lng):
    """Maps geometric coordinate grids to real Bhubaneswar landmarks"""
    # Simple bounding boxes around major hubs
    if 20.290 <= lat <= 20.300 and 85.815 <= lng <= 85.835:
        return "Bhubaneswar (Vani Vihar)"
    elif 20.250 <= lat <= 20.275 and 85.770 <= lng <= 85.795:
        return "Bhubaneswar (Khandagiri)"
    elif 20.340 <= lat <= 20.365 and 85.800 <= lng <= 85.830:
        return "Bhubaneswar (Patia)"
    else:
        return "Bhubaneswar (Central)"

def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def save_trip_to_db(data: BookRideRequest):
    db = SessionLocal()
    try:
        db_trip = HistoricalTrip(
            rider_id=data.rider_id,
            zone_id=data.zone_id,
            place_name=data.place_name,  # 📍 Saving location string
            distance_km=data.distance_km,
            demand_count=data.demand_count,
            supply_count=data.supply_count,
            surge_multiplier=data.surge_multiplier,
            total_fare=data.total_fare
        )
        db.add(db_trip)
        db.commit()
    except Exception as e:
        print(f"❌ Database write failed: {e}")
    finally:
        db.close()

# --- Endpoints ---
@app.get("/dashboard", response_class=HTMLResponse)
async def get_dashboard():
    template_path = os.path.join("templates", "dashboard.html")
    with open(template_path, "r", encoding="utf-8") as file:
        html_content = file.read()
    return HTMLResponse(content=html_content)

@app.post("/api/v1/drivers/location")
async def update_driver_location(data: DriverLocation):
    r.geoadd("drivers:locations", (data.longitude, data.latitude, data.driver_id))
    return {"status": "success"}

@app.post("/api/v1/rides/quote")
async def get_ride_quote(data: QuoteRequest):
    try:
        zone_id = f"{round(data.pickup_latitude, 3)}:{round(data.pickup_longitude, 3)}"
        place_name = get_place_name(data.pickup_latitude, data.pickup_longitude)
        
        demand_key = f"demand:zone:{zone_id}:{int(time.time() // 60)}"
        current_demand = r.incr(demand_key)
        if current_demand == 1:
            r.expire(demand_key, 120)
        
        nearby_drivers = r.georadius("drivers:locations", data.pickup_longitude, data.pickup_latitude, 2, unit="km")
        supply_count = len(nearby_drivers)
        
        distance_km = calculate_distance(data.pickup_latitude, data.pickup_longitude, data.dropoff_latitude, data.dropoff_longitude)
        base_fare = 50.00 + (distance_km * 15.00)
        
        multiplier = 1.0
        ratio = current_demand / (supply_count + 1)
        if ratio > 1.0:
            multiplier = min(1.0 + (ratio - 1.0) * 0.5, 3.5)
            
        final_fare = round(base_fare * multiplier, 2)
        
        return {
            "rider_id": data.rider_id,
            "zone_id": zone_id,
            "place_name": place_name,  # 📍 Returning text layout
            "distance_km": round(distance_km, 2),
            "market_conditions": {
                "demand_requests": current_demand,
                "available_drivers": supply_count
            },
            "pricing": {
                "surge_multiplier": round(multiplier, 2),
                "total_fare": final_fare
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/rides/book")
async def book_ride(data: BookRideRequest, background_tasks: BackgroundTasks):
    background_tasks.add_task(save_trip_to_db, data)
    return {"status": "booking_confirmed"}

@app.get("/api/v1/analytics/trips")
def get_historical_trips():
    db = SessionLocal()
    trips = db.query(HistoricalTrip).order_by(HistoricalTrip.id.desc()).limit(10).all()
    db.close()
    return trips