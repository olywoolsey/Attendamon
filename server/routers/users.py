from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from database import get_db
from models import Room, User, UserTimetable, Attendamon
from schemas import *
from util.calendar_parser import fetch_and_parse_ical


# 'prefix' avoids repeating /users in every decorator
# 'tags' helps organize your Swagger/OpenAPI docs
router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/", response_model=UserResponse)
async def create_user(user: UserCreate, db: AsyncSession = Depends(get_db)):
    # Check if user already exists
    result = await db.execute(select(User).where(User.email == user.email))
    existing_user = result.scalar_one_or_none()
    if existing_user:
        raise HTTPException(status_code=400, detail="User with this email already exists")

    new_user = User(email=user.email, is_active=user.is_active)
    
    empty_attendamon = Attendamon(
        user=new_user,
        name=f"{user.email.split('@')[0]}'s Attendamon",
        attack=10,
        defense=10,
        speed=10,
        health=100
    )
    
    db.add(new_user)
    db.add(empty_attendamon)
    
    await db.commit()
    await db.refresh(new_user)
    return new_user

@router.get("/leaderboard", response_model=List[UserResponse])
async def get_leaderboard(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).outerjoin(Attendamon).order_by(Attendamon.level.desc()).options(selectinload(User.attendamon)))
    users = result.scalars().all()
    return users

@router.get("/{user_id}", response_model=UserResponse)
async def read_user(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(User).where(User.id == user_id).options(selectinload(User.attendamon))
    )
    user = result.scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user



@router.post("/{user_id}/timetable_upload", response_model=UserResponse)
async def upload_timetable(user_id: int, timetable_data: UserTimetableUpload, db: AsyncSession = Depends(get_db)):
    # 1. Fetch the user
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # 1. fetch room names and ids from the database and store them in a dictionary for quick lookup
    result = await db.execute(select(Room))
    room_dict = {room.name: room.id for room in result.scalars()}

    # 2. Parse and process the iCal URL
    csv_data = fetch_and_parse_ical(timetable_data.ical_url)

    for line in csv_data.splitlines()[1:]:  # Skip header
        if line.strip():  # Ensure it's not an empty line
            start_time, end_time, summary, location = line.split(",")
            # Here you would typically save this data to a UserTimetable model in the database
            # For example:

            new_entry = UserTimetable(user_id=user_id, start_time=start_time, end_time=end_time, summary=summary, location=room_dict.get(location, None))
            db.add(new_entry)

    # 3. Return success message with user details
    await db.commit()
    return user

@router.post("/{user_id}/upload_time")
async def upload_time(user_id: int, entry: UserSingleTimetableEntry , db: AsyncSession = Depends(get_db)):

    new_entry = UserTimetable(user_id=user_id, start_time=entry.start_time, end_time=entry.end_time, summary=entry.summary, location=entry.location)
    db.add(new_entry)
    await db.commit()

    return {"message":"yes"}