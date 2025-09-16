from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
router = APIRouter()
class TenantCreate(BaseModel):
    name: str
    plan: str = "free"
@router.post('/create')
async def create_tenant(t: TenantCreate):
    # placeholder: create tenant in master DB
    return {"tenant_id": f"tnt_{t.name.lower().replace(' ','_')}", "name": t.name, "plan": t.plan}
