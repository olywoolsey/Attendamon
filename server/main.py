from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.middleware.cors import CORSMiddleware
from database import get_db
from routers import users, rooms, attendance, attendamon, battle

app = FastAPI()

app.include_router(users.router)
app.include_router(rooms.router)
app.include_router(attendance.router)
app.include_router(attendamon.router)
app.include_router(battle.router)

origins = [
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check(db: AsyncSession = Depends(get_db)):
    # You can now use 'db' to run queries!
    return {"status": "connected"}
