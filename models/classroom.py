from __future__ import annotations


from datetime import datetime
from pydantic import BaseModel, Field
from uuid import UUID, uuid4


class ClassRoomBase(BaseModel):
    professor_name: str = Field(
        ...,
        description="Name of professor that teaches in this classroom.",
        json_schema_extra={"example": "Ada"},
    ),
    room_number: int = Field(
        ...,
        description="Room number for this classroom.",
        json_schema_extra={"example": 501},
    )
    building_name: str = Field(
        ...,
        description="Name of building classroom is in.",
        json_schema_extra={"example": "Hamilton"},
    )
    class_name: str = Field(
        ...,
        description="Course taught in this classroom.",
        json_schema_extra={"example": "Science"},
    )
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "professor_name": "Donald Ferguson",
                    "room_number": 501,
                    "building_name": "Schapiro CESPR",
                    "class_name": "Cloud Computing",
                }
            ]
        }
    }


class ClassRoomCreate(ClassRoomBase):
    """Creation payload; ID is generated server-side but present in the base model."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "professor_name": "Julia Hirschberg",
                    "room_number": 147,
                    "building_name": "Uris Hall",
                    "class_name": "Advanced Spoken Language Processing",
                }
            ]
        }
    }


class ClassRoomRead(ClassRoomBase):
    id: UUID = Field(
        default_factory=uuid4,
        description="Server-generated ClassRoom ID.",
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
                    "professor_name": "Julia Hirschberg",
                    "room_number": 147,
                    "building_name": "Uris Hall",
                    "class_name": "Advanced Spoken Language Processing",
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }
