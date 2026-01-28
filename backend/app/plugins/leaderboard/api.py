from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from app.core.database import get_db
from app.models.user import User
from app.plugins.badges.models import UserBadge

router = APIRouter()

@router.get("/leaderboard")
def get_leaderboard(db: Session = Depends(get_db)):
    results = db.query(
        User.username,
        func.count(UserBadge.badge_id).label('badge_count')
    ).join(UserBadge, User.id == UserBadge.user_id)\
     .group_by(User.id)\
     .order_by(desc('badge_count'))\
     .all()
    
    data = [{"username": r[0], "badge_count": r[1]} for r in results]
    
    return {"status": "success", "data": data}
