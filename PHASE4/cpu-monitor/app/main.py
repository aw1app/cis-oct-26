from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI()

def get_db():
    return []

class LoginPayload(BaseModel):
    username: str
    password: str

class DeviceCreate(BaseModel):
    name: str
    cpu: int

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/auth/login")
def login(payload: LoginPayload):
    if payload.username == "admin":
        return {"access_token": "admin-token"}
    if payload.username == "viewer":
        return {"access_token": "viewer-token"}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/devices")
def list_devices(authorization: str | None = Header(default=None), db=Depends(get_db)):
    if authorization not in ("Bearer admin-token", "Bearer viewer-token"):
        raise HTTPException(status_code=401, detail="Missing or invalid token")
    return db

@app.post("/devices", status_code=201)
def create_device(
    device: DeviceCreate,
    authorization: str | None = Header(default=None),
    db=Depends(get_db),
):
    if authorization != "Bearer admin-token":
        raise HTTPException(status_code=403, detail="Admin role required")
    record = device.model_dump()
    db.append(record)
    return record