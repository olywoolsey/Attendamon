from sqlalchemy import func, desc, select
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from database import get_db
from models import *
from schemas import *

router = APIRouter(
    prefix="/attendamon",
    tags=["Attendamons"]
)

@router.get("/{user_id}", response_model=AttendamonResponse)
async def read_attendamon(user_id: int, db: AsyncSession = Depends(get_db)):

    result = await db.execute(
        select(Attendamon).where(Attendamon.user_id == user_id)
    )
    attendamon = result.scalar_one_or_none()
    if attendamon is None:
        raise HTTPException(status_code=404, detail="Attendamon not found")
    return attendamon

@router.put("/{user_id}", response_model=AttendamonResponse)
async def update_attendamon( user_id: int, attendamon_update: AttendamonResponse, db: AsyncSession = Depends(get_db) ):

    result = await db.execute(
        select(Attendamon).where(Attendamon.user_id == user_id)
    )
    attendamon = result.scalar_one_or_none()
    if attendamon is None:
        raise HTTPException(status_code=404, detail="Attendamon not found")

    # Update fields
    attendamon.xp = attendamon_update.xp
    attendamon.level = attendamon_update.level
    attendamon.name = attendamon_update.name
    attendamon.attack = attendamon_update.attack
    attendamon.defense = attendamon_update.defense
    attendamon.speed = attendamon_update.speed
    attendamon.health = attendamon_update.health
    attendamon.colour = attendamon_update.colour
    attendamon.items = attendamon_update.items

    await db.commit()
    await db.refresh(attendamon)
    return attendamon

