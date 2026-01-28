from app.core.database import SessionLocal
from app.plugins.badges.models import Badge

db = SessionLocal()

initial_badges = [
    {"name": "Newbie", "description": "Welcome to the community!", "icon": "🌱"},
    {"name": "Code Warrior", "description": "Completed 10 code challenges.", "icon": "⚔️"},
    {"name": "Bug Hunter", "description": "Reported a critical bug.", "icon": "🐛"},
    {"name": "Event Winner", "description": "Won a Hackathon.", "icon": "🏆"},
]

try:
    for badge_data in initial_badges:
        existing = db.query(Badge).filter(Badge.name == badge_data["name"]).first()
        if not existing:
            new_badge = Badge(**badge_data)
            db.add(new_badge)
            print(f"Created badge: {badge_data['name']}")
        else:
            print(f"Badge already exists: {badge_data['name']}")
    db.commit()
    print("Seed complete.")
except Exception as e:
    print(f"Error seeding badges: {e}")
finally:
    db.close()
