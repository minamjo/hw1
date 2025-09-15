from __future__ import annotations

from typing import Optional, List, Annotated
from uuid import UUID, uuid4
from datetime import date, datetime
from pydantic import BaseModel, Field, EmailStr, StringConstraints
from .patient import PatientBase


# Columbia UNI: 2–3 lowercase letters + 1–4 digits (e.g., abc1234)
UNIType = Annotated[str, StringConstraints(pattern=r"^[a-z]{2,3}\d{1,4}$")]


class DoctorBase(BaseModel):
    uni: UNIType = Field(
        ...,
        description="Columbia University UNI (2–3 lowercase letters + 1–4 digits).",
        json_schema_extra={"example": "abc1234"},
    )
    first_name: str = Field(
        ...,
        description="Given name.",
        json_schema_extra={"example": "Ada"},
    )
    last_name: str = Field(
        ...,
        description="Family name.",
        json_schema_extra={"example": "Lovelace"},
    )
    email: EmailStr = Field(
        ...,
        description="Primary email address.",
        json_schema_extra={"example": "ada@example.com"},
    )
    medical_license_no: str = Field(
        ...,
        description="Valid medical license number.",
        json_schema_extra={"example": "060-123456"},
    )


    # Embed addresses (each with persistent ID)
    patients: List[PatientBase] = Field(
        default_factory=list,
        description="Patients that go to this doctor",
        json_schema_extra={
            "example":
               [ {"first_name": "Mina",
                  "last_name": "Jo",
                  "email": "mmj2166@email.com",
                  "phone": "+1-212-222-4234",
                  "birth_date": "1815-12-10",
                  "gender": "Female",
                }]
        },
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "uni": "abc1234",
                    "first_name": "Meredith",
                    "last_name": "Grey",
                    "email": "meredithgrey@greysanatomy.com",
                    "medical_license_no": "060-121012",
                    "patients": [
                        {"first_name": "Mina",
                         "last_name": "Jo",
                         "email": "mmj2166@email.com",
                         "birth_date": "1815-12-10",
                         "gender": "Female",
                        }
                    ],
                }
            ]
        }
    }


class DoctorCreate(DoctorBase):
    """Creation payload for a Doctor."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "uni": "xy123",
                    "first_name": "Grace",
                    "last_name": "Hopper",
                    "email": "grace.hopper@navy.mil",
                    "medical_license_no": "030-123897",
                    "patients": [
                        {"first_name": "Mina",
                         "last_name": "Jo",
                         "email": "mmj2166@email.com",
                         "birth_date": "1815-12-10",
                         "gender": "Female", }
                    ],
                }
            ]
        }
    }


class DoctorUpdate(BaseModel):
    """Partial update for a Doctor; supply only fields to change."""
    uni: Optional[UNIType] = Field(
        None, description="Columbia UNI.", json_schema_extra={"example": "ab1234"}
    )
    first_name: Optional[str] = Field(None, json_schema_extra={"example": "Augusta"})
    last_name: Optional[str] = Field(None, json_schema_extra={"example": "King"})
    email: Optional[EmailStr] = Field(None, json_schema_extra={"example": "ada@newmail.com"})
    medical_license_no: Optional[str] = Field(None, json_schema_extra={"example": "181-512110"})
    patients: Optional[List[PatientBase]] = Field(
        None,
        description="Replace the entire set of patients with this list.",
        json_schema_extra={
            "example": [

                {
                "first_name": "Mina",
                 "last_name": "Jo",
                 "email": "mmj2166@email.com",
                 "birth_date": "1815-12-10",
                 "gender": "Female",}

            ]
        },
    )



    model_config = {
        "json_schema_extra": {
            "examples": [
                {"first_name": "Ada", "last_name": "Byron"},
                {"medical_license_no": "141-555501"},
                {
                    "patients": [
                        {"first_name": "Mina",
                         "last_name": "Jo",
                         "email": "mmj2166@email.com",
                         "birth_date": "1815-12-10",
                         }
                    ]
                },
            ]
        }
    }


class DoctorRead(DoctorBase):
    """Server representation returned to clients."""
    id: UUID = Field(
        default_factory=uuid4,
        description="Server-generated Person ID.",
        json_schema_extra={"example": "99999999-9999-4999-8999-999999999999"},
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Creation timestamp (UTC).",
        json_schema_extra={"example": "2025-01-15T10:20:30Z"},
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp (UTC).",
        json_schema_extra={"example": "2025-01-16T12:00:00Z"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "99999999-9999-4999-8999-999999999999",
                    "uni": "abc1234",
                    "first_name": "Meredith",
                    "last_name": "Grey",
                    "email": "meredithgrey@greysanatomy.com",
                    "medical_license_no": "060-121012",
                    "patients": [
                        {"first_name": "Mina",
                         "last_name": "Jo",
                         "email": "mmj2166@email.com",
                         "birth_date": "1815-12-10",

                         }
                    ],
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }
