from database import SessionLocal
from models import User

db = SessionLocal()

print("Checking database...")

users = db.query(User).all()

if not users:
    print("Database is empty!")
else:
    for user in users:
        print(user.id, user.name, user.email)

db.close()