"""One FastAPI endpoint: send study hours, get Pass or Fail."""

from fastapi import FastAPI
from pydantic import BaseModel, Field

from model import simple

app = FastAPI(title="Pass or Fail API")


class Student(BaseModel):
    hours: float = Field(ge=0, le=24)  # must be between 0 and 24


@app.post("/predict")
def predict(student: Student):
    answer = simple.predict([[student.hours]])[0]
    return {"hours": student.hours, "result": "Pass" if answer == 1 else "Fail"}
