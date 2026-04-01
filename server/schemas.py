from pydantic import BaseModel, field_validator
from typing import List, Optional

# --- User Schemas ---
class UserBase(BaseModel):
    email: str
    is_active: bool = True

class UserCreate(UserBase):
    
    class Config:
        from_attributes = True

class UserTimetableUpload(BaseModel):
    ical_url: str

    class Config:
        from_attributes = True

class UserSingleTimetableEntry(BaseModel):
    start_time: str
    end_time: str
    summary: str
    location: Optional[str] = None

    class Config:
        from_attributes = True


class UserResponse(UserBase):
    id: int
    attendamon: Optional["AttendamonResponse"] = None
    
    class Config:
        from_attributes = True

# --- Attendamon Schemas ---

class AttendamonBase(BaseModel):
    user_id: int

class AttendamonResponse(AttendamonBase):
    xp: int
    level: int
    name: str
    attack: int
    defense: int
    speed: int
    health: int
    colour: Optional[str] = "Green"
    items: Optional[str] = ""

    class Config:
        from_attributes = True

# --- LeaderBoard Schemas ---


# --- BSSID Schemas ---
class BSSIDBase(BaseModel):
    mac_address: str

class BSSIDCreate(BSSIDBase):
    pass

class BSSIDResponse(BSSIDBase):
    id: int
    
    class Config:
        from_attributes = True

# --- Room Schemas ---
class RoomBase(BaseModel):
    name: str
    is_active: bool = True

class RoomCreate(BaseModel):
    name: str
    # User sends: "00:11, 22:33, 44:55"
    bssids: List[str] = [] 

    @field_validator("bssids", mode="before")
    @classmethod
    def split_bssids(cls, v):
        if isinstance(v, str) and v:
            # Split by comma and strip whitespace from each MAC
            return [mac.strip() for mac in v.split(",") if mac.strip()]
        return v if isinstance(v, list) else []

class RoomResponse(RoomBase):
    id: int
    # This allows the API to return the list of linked BSSIDs
    bssids: List[BSSIDResponse] = []

    class Config:
        # This is CRITICAL: it tells Pydantic to read data 
        # from SQLAlchemy objects (obj.id) instead of just dictionaries
        from_attributes = True


class AttendanceBase(BaseModel):
    user_id: int
    room_id: int


class AttendanceCreate(AttendanceBase):
    pass

class AttendanceResponse(AttendanceBase):
    id: int

    class Config:
        from_attributes = True