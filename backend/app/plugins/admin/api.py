from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.user import User
from app.plugins.badges.models import UserBadge, Badge
from app.core.auth import get_current_active_user # We need to implement this dependency
from pydantic import BaseModel

router = APIRouter()

# Dependency placeholder - needs implementation in core/auth.py or security.py
def get_current_admin_user(current_user: User = Depends(get_current_active_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not enough privileges")
    return current_user

class UserList(BaseModel):
    id: int
    username: str
    email: str
    is_admin: bool
    
    class Config:
        from_attributes = True

class UserListResponse(BaseModel):
    status: str
    data: List[UserList]

class BadgeAwardRequest(BaseModel):
    badge_id: int

@router.get("/admin/users", response_model=UserListResponse)
def get_all_users(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_admin_user)
):
    users = db.query(User).offset(skip).limit(limit).all()
    return {"status": "success", "data": users}

@router.post("/admin/users/{user_id}/badges")
def award_badge(
    user_id: int, 
    request: BadgeAwardRequest, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
        
    badge = db.query(Badge).filter(Badge.id == request.badge_id).first()
    if not badge:
        raise HTTPException(status_code=404, detail="Badge not found")
        
    # Check if already awarded?
    existing = db.query(UserBadge).filter(UserBadge.user_id == user_id, UserBadge.badge_id == request.badge_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="User already has this badge")
        
    new_user_badge = UserBadge(user_id=user_id, badge_id=request.badge_id)
    db.add(new_user_badge)
    db.commit()
    db.refresh(new_user_badge)
    
    return {"status": "success", "data": new_user_badge}
