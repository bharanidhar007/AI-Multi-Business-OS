from fastapi import FastAPI
from .routers import health, auth, tenants, crm
app = FastAPI(title="AI Business OS - Backend (MVP)")
app.include_router(health.router, prefix="/health")
app.include_router(auth.router, prefix="/auth")
app.include_router(tenants.router, prefix="/tenants")
app.include_router(crm.router, prefix="/crm")
@app.on_event("startup")
async def startup():
    print("Starting up - connect to DB / Redis (placeholder)")
