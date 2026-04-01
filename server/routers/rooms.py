from sqlalchemy import func, desc, select
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from database import get_db
from models import Room, BSSID, room_bssid_association # Assuming your models are in models.py
from schemas import RoomResponse, RoomCreate, RoomBase
from pprint import pprint

router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"]
)

@router.post("/register", response_model=RoomResponse)
async def register_room(room_data: RoomCreate, db: AsyncSession = Depends(get_db)):
    # 1. Fetch Room AND its BSSIDs immediately using selectinload
    stmt = (
        select(Room)
        .where(Room.name == room_data.name)
        .options(selectinload(Room.bssids)) # Load this immediately!
    )
    result = await db.execute(stmt)
    new_room = result.scalar_one_or_none()

    if not new_room:
        new_room = Room(name=room_data.name, bssids=[])
        db.add(new_room)
        await db.flush() 
    
    # Now new_room.bssids is a loaded list, not a "lazy" trigger.
    
    if room_data.bssids:
        # 2. Bulk Fetch existing BSSIDs
        stmt = select(BSSID).where(BSSID.mac_address.in_(room_data.bssids))
        result = await db.execute(stmt)
        existing_bssids = {b.mac_address: b for b in result.scalars().all()}

        # To avoid duplicates if the room already had some BSSIDs:
        current_macs = {b.mac_address for b in new_room.bssids}

        for mac in room_data.bssids:
            if mac in current_macs:
                continue
            
            if mac in existing_bssids:
                new_room.bssids.append(existing_bssids[mac])
            else:
                new_bssid = BSSID(mac_address=mac)
                # No need for db.add(new_bssid) explicitly usually, 
                # appending to the relationship handles the cascade.
                new_room.bssids.append(new_bssid)
 
    await db.commit()
    
    # Refresh to ensure we return the latest state
    await db.refresh(new_room, ["bssids"])
    return new_room

# Endpoint to create a room with no BSSIDs
@router.post("/empty", response_model=RoomResponse)
async def create_empty_room(room_data: RoomBase, db: AsyncSession = Depends(get_db)):
    new_room = Room(name=room_data.name)
    db.add(new_room)
    await db.commit()
    final_query = await db.execute(
        select(Room).where(Room.id == new_room.id).options(selectinload(Room.bssids))
    )
    return final_query.scalar_one()

# 4. Get Room with all its BSSIDs
@router.get("/query")
async def query_room(bssids: list[str] = Query([]), db: AsyncSession = Depends(get_db)):
    pprint(bssids)

    stmt = (
    select(Room, func.count(BSSID.id).label("match_count"))
    .select_from(Room)
    .join(
        room_bssid_association, 
        Room.id == room_bssid_association.c.room_id
    )
    .join(
        BSSID, 
        BSSID.id == room_bssid_association.c.bssid_id
    )
    # 1. Filter: Keep only the connections where the BSSID matches your input list
    .where(BSSID.mac_address.in_(bssids)) 
    
    # 2. Group: Collapse the results by Room
    .group_by(Room) 
    
    # 3. Order: Put the rooms with the highest number of overlapping BSSIDs first
    .order_by(desc("match_count")) 
    
    # 4. Limit: Only take the top 5
    .limit(5)
)


    result = await db.execute(
        stmt
    )
    rooms = result.all()
    pprint(rooms)
    if rooms == [] or not rooms:
        raise HTTPException(status_code=404, detail="Rooms not found")


    res = [
        {
            "id": row.id,
            "name": row.name,
            "is_active": row.is_active,
            "match_count": count,
        }
        for row,count in rooms
    ]

    pprint(res)
    return res 

# 4. Get Room with all its BSSIDs
@router.get("/{room_id}", response_model=RoomResponse)
async def get_room(room_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Room).where(Room.id == room_id).options(selectinload(Room.bssids))
    )
    room = result.scalar_one_or_none()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    return room