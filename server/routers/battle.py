from sqlalchemy import func, desc, select
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from datetime import datetime, timedelta
from database import get_db
from models import *
from schemas import *
import battler

router = APIRouter(
    prefix="/battles",
    tags=["Battles"]
)

# create battle with ranking system
@router.post("/")
async def create_battle(room_id: int , db: AsyncSession = Depends(get_db)):
    # Fetch the room and get users in the room right now
    # latest full hour
    last_hour = datetime.now().replace(minute=0, second=0, microsecond=0)

    result = await db.execute(
        select(UserTimetable).where(
            UserTimetable.end_time == last_hour.strftime("%Y-%m-%d %H:%M:%S+00:00"),
            UserTimetable.location == room_id,
        )
    )
    users_in_room = result.scalars().all()

    # get attendamon for each user
    # create array of arrays of attendamon stats and ids
    attendamon_stats = []
    for entry in users_in_room:
        attendamon_result = await db.execute(
            select(Attendamon).where(Attendamon.user_id == entry.user_id)
        )
        attendamon = attendamon_result.scalar_one_or_none()
        if attendamon:
            attendamon_stats.append({
                "user_id": entry.user_id,
                "attack": attendamon.attack,
                "defence": attendamon.defense,
                "speed": attendamon.speed,
                "health": attendamon.health
            })
    battle_results = battler.battle(attendamon_stats)

    db.add(Battles(Room_id=room_id))
    await db.commit()
    battle = await db.execute(select(Battles).where(Battles.Room_id == room_id).order_by(desc(Battles.created_at)).limit(1))
    battle = battle.scalar_one()


    for rank, user_id in enumerate(battle_results, start=1):
        db.add(BattleResults(battle_id=(battle.id), Attendamon_id=user_id, ranking=rank))
    await db.commit()


    return { "results": battle_results}

@router.get("/")
async def read_battle(room_id: int , db: AsyncSession = Depends(get_db)):
    # Fetch the room and get users in the room right now
    # latest full hour
    last_hour = datetime.now().replace(minute=0, second=0, microsecond=0)

    result = await db.execute(
        select(UserTimetable).where(
            UserTimetable.end_time == last_hour.strftime("%Y-%m-%d %H:%M:%S+00:00"),
            UserTimetable.location == room_id,
        )
    )
    users_in_room = result.scalars().all()

    # get attendamon for each user
    # create array of arrays of attendamon stats and ids
    attendamon_stats = []
    for entry in users_in_room:
        attendamon_result = await db.execute(
            select(Attendamon).where(Attendamon.user_id == entry.user_id)
        )
        attendamon = attendamon_result.scalar_one_or_none()
        if attendamon:
            attendamon_stats.append({
                "user_id": entry.user_id,
                "attack": attendamon.attack,
                "defence": attendamon.defense,
                "speed": attendamon.speed,
                "health": attendamon.health
            })


    return { "results": attendamon_stats}

        