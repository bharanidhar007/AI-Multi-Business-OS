from fastapi import APIRouter, Depends
from pydantic import BaseModel
router = APIRouter()
class Lead(BaseModel):
    name: str
    phone: str
    email: str | None = None
    source: str | None = None
@router.post('/leads')
async def create_lead(lead: Lead):
    # placeholder: persist lead under tenant scope
    return {"status": "created", "lead": lead}
