from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from app.core.database import get_db
from app.models.user import User
from app.plugins.badges.models import UserBadge, Badge

router = APIRouter()

@router.get("/leaderboard")
def get_leaderboard(db: Session = Depends(get_db)):
    results = db.query(
        User.id,
        User.username,
        func.count(UserBadge.badge_id).label('badge_count')
    ).outerjoin(UserBadge, User.id == UserBadge.user_id)\
     .group_by(User.id)\
     .order_by(desc('badge_count'))\
     .all()
    
    data = [{"id": r[0], "username": r[1], "badge_count": r[2]} for r in results]
    
    return {"status": "success", "data": data}

from collections import defaultdict

@router.get("/leaderboard/user/{user_id}")
def get_user_badges_for_leaderboard(user_id: int, db: Session = Depends(get_db)):
    user_badges = db.query(
        Badge.id,
        Badge.name,
        Badge.icon,
        UserBadge.awarded_at
    ).join(Badge, UserBadge.badge_id == Badge.id)\
     .filter(UserBadge.user_id == user_id)\
     .order_by(UserBadge.awarded_at.desc())\
     .all()

    grouped_badges = defaultdict(lambda: {"count": 0, "awarded_dates": []})

    for r in user_badges:
        badge_id, name, icon, awarded_at = r
        key = (badge_id, name, icon)
        grouped_badges[key]["count"] += 1
        grouped_badges[key]["awarded_dates"].append(awarded_at)

    data = [
        {
            "id": key[0], 
            "name": key[1], 
            "icon": key[2], 
            "count": value["count"], 
            "awarded_dates": value["awarded_dates"]
        } 
        for key, value in grouped_badges.items()
    ]
    
    return {"status": "success", "data": data}

