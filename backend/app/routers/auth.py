from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from ..core import security
router = APIRouter()
class LoginReq(BaseModel):
    email: str
    password: str
@router.post('/login')
async def login(req: LoginReq):
    # placeholder: validate user
    if req.email == 'admin@example.com' and req.password == 'password':
        token = security.create_access_token({"sub": req.email, "role": "owner", "tenant_id": "master"})
        return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Invalid credentials")
