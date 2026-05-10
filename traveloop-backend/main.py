from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.auth_router import router as auth_router
from routers.trips import router as trips_router
from routers.trips import share_router
from routers.stops import router as stops_router
from routers.cities import router as cities_router
from routers.budget import router as budget_router

app = FastAPI(title="Traveloop API")

# Allow all origins for hackathon
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router)
app.include_router(trips_router)
app.include_router(share_router)
app.include_router(stops_router)
app.include_router(cities_router)
app.include_router(budget_router)

@app.get("/")
async def root():
    return {"status": "Traveloop API running"}
