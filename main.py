from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal, engine
from models import Base, University
from schemas import UniversityCreate, UniversityResponse
from models import Scholarship
from schemas import ScholarshipCreate, ScholarshipResponse
from models import Application
from schemas import ApplicationCreate, ApplicationResponse

app = FastAPI(title="UniRoute")

Base.metadata.create_all(bind=engine)


# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE
@app.post("/universities/", response_model=UniversityResponse)
def create_university(
    university: UniversityCreate,
    db: Session = Depends(get_db)
):
    new_university = University(
        name=university.name,
        country=university.country,
        program=university.program
    )

    db.add(new_university)
    db.commit()
    db.refresh(new_university)

    return new_university


# READ
@app.get("/universities/", response_model=list[UniversityResponse])
def get_universities(db: Session = Depends(get_db)):
    return db.query(University).all()


# UPDATE
@app.put("/universities/{university_id}", response_model=UniversityResponse)
def update_university(
    university_id: int,
    university: UniversityCreate,
    db: Session = Depends(get_db)
):
    existing_university = db.query(University).filter(
        University.id == university_id
    ).first()

    if existing_university is None:
        raise HTTPException(status_code=404, detail="University not found")

    existing_university.name = university.name
    existing_university.country = university.country
    existing_university.program = university.program

    db.commit()
    db.refresh(existing_university)

    return existing_university


# DELETE
@app.delete("/universities/{university_id}")
def delete_university(
    university_id: int,
    db: Session = Depends(get_db)
):
    university = db.query(University).filter(
        University.id == university_id
    ).first()

    if university is None:
        raise HTTPException(status_code=404, detail="University not found")

    db.delete(university)
    db.commit()

    return {"message": "University deleted successfully"}

# CREATE
@app.post("/scholarships/", response_model=ScholarshipResponse)
def create_scholarship(
    scholarship: ScholarshipCreate,
    db: Session = Depends(get_db)
):
    university = db.query(University).filter(
        University.id == scholarship.university_id
    ).first()

    if university is None:
        raise HTTPException(status_code=404, detail="University not found")

    new_scholarship = Scholarship(**scholarship.model_dump())

    db.add(new_scholarship)
    db.commit()
    db.refresh(new_scholarship)

    return new_scholarship


# READ
@app.get("/scholarships/", response_model=list[ScholarshipResponse])
def get_scholarships(db: Session = Depends(get_db)):
    return db.query(Scholarship).all()


# UPDATE
@app.put("/scholarships/{scholarship_id}", response_model=ScholarshipResponse)
def update_scholarship(
    scholarship_id: int,
    scholarship: ScholarshipCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(Scholarship).filter(
        Scholarship.id == scholarship_id
    ).first()

    if existing is None:
        raise HTTPException(status_code=404, detail="Scholarship not found")

    university = db.query(University).filter(
        University.id == scholarship.university_id
    ).first()

    if university is None:
        raise HTTPException(status_code=404, detail="University not found")

    for key, value in scholarship.model_dump().items():
        setattr(existing, key, value)

    db.commit()
    db.refresh(existing)

    return existing


# DELETE
@app.delete("/scholarships/{scholarship_id}")
def delete_scholarship(
    scholarship_id: int,
    db: Session = Depends(get_db)
):
    scholarship = db.query(Scholarship).filter(
        Scholarship.id == scholarship_id
    ).first()

    if scholarship is None:
        raise HTTPException(status_code=404, detail="Scholarship not found")

    db.delete(scholarship)
    db.commit()

    return {"message": "Scholarship deleted successfully"}

# CREATE
@app.post("/applications/", response_model=ApplicationResponse)
def create_application(
    application: ApplicationCreate,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.id == application.user_id
    ).first()

    university = db.query(University).filter(
        University.id == application.university_id
    ).first()

    if user is None or university is None:
        raise HTTPException(status_code=404, detail="User or university not found")

    new_application = Application(**application.model_dump())

    db.add(new_application)
    db.commit()
    db.refresh(new_application)

    return new_application


# READ
@app.get("/applications/", response_model=list[ApplicationResponse])
def get_applications(db: Session = Depends(get_db)):
    return db.query(Application).all()


# UPDATE
@app.put("/applications/{application_id}", response_model=ApplicationResponse)
def update_application(
    application_id: int,
    application: ApplicationCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(Application).filter(
        Application.id == application_id
    ).first()

    if existing is None:
        raise HTTPException(status_code=404, detail="Application not found")

    for key, value in application.model_dump().items():
        setattr(existing, key, value)

    db.commit()
    db.refresh(existing)

    return existing


# DELETE
@app.delete("/applications/{application_id}")
def delete_application(
    application_id: int,
    db: Session = Depends(get_db)
):
    application = db.query(Application).filter(
        Application.id == application_id
    ).first()

    if application is None:
        raise HTTPException(status_code=404, detail="Application not found")

    db.delete(application)
    db.commit()

    return {"message": "Application deleted successfully"}