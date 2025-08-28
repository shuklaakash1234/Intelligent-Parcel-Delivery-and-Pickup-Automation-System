from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import parcels, routes, schedule, tracking, audit
from app.config import settings

app = FastAPI(
    title="Intelligent Parcel System",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOW_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(parcels.router, prefix="/parcels", tags=["Parcels"])
app.include_router(routes.router,  prefix="/routes",  tags=["Routes"])
app.include_router(schedule.router, prefix="/schedule", tags=["Schedule"])
app.include_router(tracking.router, prefix="/tracking", tags=["Tracking"])
app.include_router(audit.router,    prefix="/audit",    tags=["Audit"])

@app.get("/")
def root():
    return {"status": "ok", "service": "Intelligent Parcel Delivery System"}
