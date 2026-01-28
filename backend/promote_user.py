from app.core.database import SessionLocal
from app.models.user import User

db = SessionLocal()
try:
    user = db.query(User).filter(User.username == "Eloise").first()
    if user:
        user.is_admin = True
        db.commit()
        print(f"SUCCESS: User {user.username} is now an admin.")
    else:
        print("ERROR: User not found.")
except Exception as e:
    print(f"ERROR: {e}")
finally:
    db.close()
