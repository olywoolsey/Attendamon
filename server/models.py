from datetime import datetime
from typing import List, Optional
from sqlalchemy import Column, ForeignKey, Table, func, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

room_bssid_association = Table(
    "room_bssid_association",
    Base.metadata,
    Column("room_id", ForeignKey("rooms.id"), primary_key=True),
    Column("bssid_id", ForeignKey("bssids.id"), primary_key=True),
)

class User(Base):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(unique=True, index=True)
    is_active: Mapped[bool] = mapped_column(default=True)
    
    attendamon: Mapped["Attendamon"] = relationship(back_populates="user")

class Attendamon(Base):
    __tablename__ = "attendamon"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), unique=True)
    xp: Mapped[int] = mapped_column(default=0)
    level: Mapped[int] = mapped_column(default=1)
    name: Mapped[str] = mapped_column()
    attack: Mapped[int] = mapped_column()
    defense: Mapped[int] = mapped_column()
    speed: Mapped[int] = mapped_column()
    health: Mapped[int] = mapped_column()
    colour: Mapped[Optional[str]] = mapped_column(default="Green")
    items: Mapped[Optional[str]] = mapped_column(default="")

    user: Mapped["User"] = relationship(back_populates="attendamon")

class Room(Base):
    __tablename__ = "rooms"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(unique=True, index=True)
    is_active: Mapped[bool] = mapped_column(default=True)
    
    bssids: Mapped[List["BSSID"]] = relationship(
        secondary=room_bssid_association, 
        back_populates="rooms"
    )

class BSSID(Base):
    __tablename__ = "bssids"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    mac_address: Mapped[str] = mapped_column(index=True)
    
    rooms: Mapped[List["Room"]] = relationship(
        secondary=room_bssid_association, 
        back_populates="bssids"
    )

class UserTimetable(Base):
    __tablename__ = "user_timetables"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    start_time: Mapped[str] = mapped_column()
    end_time: Mapped[str] = mapped_column()
    summary: Mapped[str] = mapped_column()
    location: Mapped[int] = mapped_column(ForeignKey("rooms.id"), nullable=True)

class Attendance(Base):
    __tablename__ = "attendance"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    room_id: Mapped[int] = mapped_column(ForeignKey("rooms.id"))

class Battles(Base):
    __tablename__ = "battles"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    Room_id: Mapped[int] = mapped_column(ForeignKey("rooms.id"))

class BattleResults(Base):
    __tablename__ = "battle_results"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    battle_id: Mapped[int] = mapped_column(ForeignKey("battles.id"))
    Attendamon_id: Mapped[int] = mapped_column(ForeignKey("attendamon.id"))
    ranking: Mapped[int] = mapped_column()

    