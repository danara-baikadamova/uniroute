
from database import SessionLocal, engine
from models import Base, User, University

# Create tables if they do not exist
Base.metadata.create_all(bind=engine)

db = SessionLocal()

try:
    # Create or find user
    user = db.query(User).filter(
        User.email == "danara@example.com"
    ).first()

    if user is None:
        user = User(
            name="Danara",
            email="danara@example.com"
        )
        db.add(user)
        db.flush()

    # Test universities (10 records)
    universities = [
        ("Nazarbayev University", "Kazakhstan", "Business Administration"),
        ("Emirates Aviation University", "UAE", "Aviation Management"),
        ("Technical University of Munich", "Germany", "Management"),
        ("University of Warsaw", "Poland", "Business Management"),
        ("University of Debrecen", "Hungary", "Economics"),
        ("University of Bologna", "Italy", "International Business"),
        ("University of Twente", "Netherlands", "Business Administration"),
        ("Coventry University", "UK", "Aviation Management"),
        ("RMIT University", "Australia", "Management"),
        ("University of Auckland", "New Zealand", "Business"),
    ]

    added = 0

    for name, country, program in universities:
        existing = db.query(University).filter(
            University.name == name,
            University.country == country
        ).first()

        if existing is None:
            university = University(
                name=name,
                country=country,
                program=program,
                user_id=user.id
            )
            db.add(university)
            added += 1

    db.commit()

    print("Seed completed successfully!")
    print(f"Universities added: {added}")
    print(f"Total universities: {db.query(University).count()}")
    print(f"Total users: {db.query(User).count()}")

except Exception:
    db.rollback()
    raise

finally:
    db.close()
