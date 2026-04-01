from sqlalchemy import select
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from models import Room, Attendance, User # Assuming your models are in models.py
from schemas import AttendanceResponse, AttendanceBase

router = APIRouter()

@router.post("/attendance", response_model=AttendanceResponse)
async def register_attendance(attendance_data: AttendanceBase, db: AsyncSession = Depends(get_db)):
    # Ensure the user exists
    result = await db.execute(select(User).where(User.id == attendance_data.user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Ensure that the room exists
    result = await db.execute(select(Room).where(Room.id == attendance_data.room_id))
    room = result.scalar_one_or_none()
    if not room:
        raise HTTPException(status_code=404, detail="User not found")

    new_attendance = Attendance(user_id=attendance_data.user_id, room_id=attendance_data.room_id)
    db.add(new_attendance)

    await db.commit()
    await db.refresh(new_attendance)

    return new_attendance
    