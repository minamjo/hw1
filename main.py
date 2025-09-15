from __future__ import annotations

import os
import socket
from datetime import datetime

from typing import Dict, List
from uuid import UUID

from fastapi import FastAPI, HTTPException
from fastapi import Query, Path
from typing import Optional

from models.health import Health
from models.doctor import DoctorCreate, DoctorRead, DoctorUpdate
from models.patient import PatientCreate, PatientRead, PatientUpdate

port = int(os.environ.get("FASTAPIPORT", 8000))

# -----------------------------------------------------------------------------
# Fake in-memory "databases"
# -----------------------------------------------------------------------------
persons: Dict[UUID, PersonRead] = {}
addresses: Dict[UUID, AddressRead] = {}
doctors: Dict[UUID, DoctorRead] = {}
patients: Dict[UUID, PatientRead] = {}

app = FastAPI(
    title="Doctor/Patient API",
    description="Demo FastAPI app using Pydantic v2 models for Doctor and Patient",
    version="0.1.0",
)

def make_health(echo: Optional[str], path_echo: Optional[str]=None) -> Health:
    return Health(
        status=200,
        status_message="OK",
        timestamp=datetime.utcnow().isoformat() + "Z",
        ip_address=socket.gethostbyname(socket.gethostname()),
        echo=echo,
        path_echo=path_echo
    )

@app.get("/health", response_model=Health)
def get_health_no_path(echo: str | None = Query(None, description="Optional echo string")):
    # Works because path_echo is optional in the model
    return make_health(echo=echo, path_echo=None)

@app.get("/health/{path_echo}", response_model=Health)
def get_health_with_path(
    path_echo: str = Path(..., description="Required echo in the URL path"),
    echo: str | None = Query(None, description="Optional echo string"),
):
    return make_health(echo=echo, path_echo=path_echo)


# -----------------------------------------------------------------------------
# Doctor endpoints
# -----------------------------------------------------------------------------
@app.post("/doctors", response_model=DoctorRead, status_code=201)
def create_doctor(doctor: DoctorCreate):
    doctor_read = DoctorRead(**doctor.model_dump())
    doctors[doctor_read.id] = doctor_read
    return doctor_read

@app.get("/doctors", response_model=List[DoctorRead])
def list_doctors(
        uni: Optional[str] = Query(None, description="Filter by Columbia UNI"),
        first_name: Optional[str] = Query(None, description="Filter by first name"),
        last_name: Optional[str] = Query(None, description="Filter by last name"),
        email: Optional[str] = Query(None, description="Filter by email"),
        medical_license_no: Optional[str] = Query(None, description="Filter by medical license number"),

):
    results = list(doctors.values())
    if uni is not None:
        results = [p for p in results if p.uni == uni]
    if first_name is not None:
        results = [p for p in results if p.first_name == first_name]
    if last_name is not None:
        results = [p for p in results if p.last_name == last_name]
    if email is not None:
        results = [p for p in results if p.email == email]
    if medical_license_no is not None:
        results = [p for p in results if p.medical_license_no == medical_license_no]



    if len(results) == 0:
        raise HTTPException(status_code=501, detail="Doctor DOES NOT EXIST")
    return results

@app.get("/doctors/{doctor_id}", response_model=DoctorRead)
def get_doctor(doctor_id: UUID):
    if doctor_id not in doctors:
        raise HTTPException(status_code=404, detail="Doctor not found")

@app.put("/doctors/{doctor_id}", response_model=DoctorRead)
def update_doctor(doctor_id: UUID, doctor: DoctorUpdate):
    raise HTTPException(status_code=501, detail="NOT IMPLEMENTED")

@app.delete("/doctors/{doctor_id}", response_model=DoctorRead)
def delete_doctor(doctor_id: UUID):
    if doctor_id not in doctors:
        raise HTTPException(status_code=404, detail="Doctor not found")
    doctors[doctor_id].delete()
    return doctors[doctor_id]


@app.get("/patients", response_model=List[PatientRead])
def list_patients():
    raise HTTPException(status_code=501, detail="NOT IMPLEMENTED")

@app.post("/patients", response_model=PatientRead, status_code=201)
def create_patient(patient: PatientCreate):
    patient_read = PatientRead(**patient.model_dump())
    patients[patient_read.id] = patient_read
    return patient_read

@app.get("/patients/{patient_id}", response_model=PatientRead)
def get_patient(patient_id: UUID):
    if patient_id not in patients:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patients[patient_id]

@app.put("/patients/{patient_id}", response_model=PatientRead)
def update_patient(patient_id: UUID, patient: PatientUpdate):
    raise HTTPException(status_code=501, detail="NOT IMPLEMENTED")

@app.delete("/patients/{patient_id}", response_model=PatientRead)
def delete_patient(patient_id: UUID):
    if patient_id not in patients:
        raise HTTPException(status_code=404, detail="Patient not found")
    patients[patient_id].delete()
    return patients[patient_id]
# -----------------------------------------------------------------------------
# Root
# -----------------------------------------------------------------------------
@app.get("/")
def root():
    return {"message": "Welcome to the Patient/Doctor API. See /docs for OpenAPI UI."}

# -----------------------------------------------------------------------------
# Entrypoint for `python main.py`
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
