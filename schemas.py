from pydantic import BaseModel


class UniversityCreate(BaseModel):
    name: str
    country: str
    program: str


class UniversityResponse(BaseModel):
    id: int
    name: str
    country: str
    program: str

    class Config:
        from_attributes = True

        from pydantic import BaseModel


class UniversityCreate(BaseModel):
    name: str
    country: str
    program: str


class UniversityResponse(BaseModel):
    id: int
    name: str
    country: str
    program: str

    class Config:
        from_attributes = True

class ScholarshipCreate(BaseModel):
    name: str
    amount: str
    requirements: str
    university_id: int


class ScholarshipResponse(BaseModel):
    id: int
    name: str
    amount: str
    requirements: str
    university_id: int

    class Config:
        from_attributes = True

class ApplicationCreate(BaseModel):
    status: str
    deadline: str
    user_id: int
    university_id: int


class ApplicationResponse(BaseModel):
    id: int
    status: str
    deadline: str
    user_id: int
    university_id: int

    class Config:
        from_attributes = True