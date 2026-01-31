from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.core.auth import get_current_active_user
from app.models.user import User
from .models import Badge, UserBadge
from .schemas import Badge as BadgeSchema, BadgeCreate, BadgeAward, UserBadge as UserBadgeSchema

from pydantic import BaseModel

router = APIRouter()

class BadgeListResponse(BaseModel):
    status: str
    data: List[BadgeSchema]

class UserBadgeListResponse(BaseModel):
    status: str
    data: List[UserBadgeSchema]

@router.get("/badges", response_model=BadgeListResponse)
def get_badges(db: Session = Depends(get_db)):
    badges = db.query(Badge).all()
    return {"status": "success", "data": badges}

@router.post("/badges", status_code=status.HTTP_201_CREATED)
def create_badge(
    badge: BadgeCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not authorized")
        
    db_badge = Badge(**badge.dict())
    db.add(db_badge)
    db.commit()
    db.refresh(db_badge)
    return {"status": "success", "data": db_badge}

@router.post("/badges/award", status_code=status.HTTP_201_CREATED)
def award_badge(
    award_req: BadgeAward, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not authorized")

    # Check if user exists
    user = db.query(User).filter(User.id == award_req.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
        
    # Always create a new award record, allowing duplicates.
    new_award = UserBadge(user_id=award_req.user_id, badge_id=award_req.badge_id)
    db.add(new_award)
    db.commit()
    db.refresh(new_award)
    return {"status": "success", "data": new_award}

@router.get("/badges/my", response_model=UserBadgeListResponse)
def get_my_badges(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    user_badges = db.query(UserBadge).filter(UserBadge.user_id == current_user.id).all()
    # We rely on relationship lazy loading or we need to join if we want badge details
    # The Pydantic schema expects 'badge' field nested if we defined it that way
    
    return {"status": "success", "data": user_badges}


@router.get("/user_badges/user/{user_id}", response_model=UserBadgeListResponse)
def get_user_badges_by_user_id(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    A debug endpoint to get all raw UserBadge entries for a specific user.
    """
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    user_badges = db.query(UserBadge).filter(UserBadge.user_id == user_id).all()
    return {"status": "success", "data": user_badges}


@router.get("/badges/{badge_id}")
def get_badge(badge_id: int, db: Session = Depends(get_db)):
    badge = db.query(Badge).filter(Badge.id == badge_id).first()
    if not badge:
        raise HTTPException(status_code=404, detail="Badge not found")
    
    earners = db.query(UserBadge).filter(UserBadge.badge_id == badge_id).all()
    
    return {"status": "success", "data": {"badge": badge, "earners": earners}}

@router.post("/badges/remove", status_code=status.HTTP_200_OK)
def remove_badge(
    award_req: BadgeAward,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not authorized")

    user_badge = db.query(UserBadge).filter(
        UserBadge.user_id == award_req.user_id,
        UserBadge.badge_id == award_req.badge_id
    ).first()

    if not user_badge:
        raise HTTPException(status_code=404, detail="Badge award not found for this user")

    db.delete(user_badge)
    db.commit()
    return {"status": "success", "message": "Badge removed successfully"}
