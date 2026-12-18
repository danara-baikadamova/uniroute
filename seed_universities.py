from database import SessionLocal
from models import University

db = SessionLocal()

universities = [
    University(
        name="Nazarbayev University",
        country="Kazakhstan",
        program="Business Administration"
    ),
    University(
        name="Emirates Aviation University",
        country="UAE",
        program="Aviation Management"
    ),
    University(
        name="Technical University of Munich",
        country="Germany",
        program="Management"
    )
]

for university in universities:
    db.add(university)

db.commit()

print("Universities added successfully!")

db.close()