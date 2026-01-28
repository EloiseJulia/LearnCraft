from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class BadgeBase(BaseModel):
    name: str
    description: Optional[str] = None
    icon: Optional[str] = None

class BadgeCreate(BadgeBase):
    pass

class Badge(BadgeBase):
    id: int

    class Config:
        from_attributes = True

class BadgeAward(BaseModel):
    user_id: int
    badge_id: int

class UserBadge(BaseModel):
    user_id: int
    badge_id: int
    awarded_at: datetime
    badge: Optional[Badge] = None
    
    class Config:
        from_attributes = True
