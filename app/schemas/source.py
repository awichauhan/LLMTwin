from datetime import datetime

from pydantic import BaseModel, ConfigDict


class SourceCreate(BaseModel):
    filename: str
    content_type: str
    storage_location: str
    checksum: str


class SourceRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    filename: str
    content_type: str
    storage_location: str
    checksum: str
    status: str
    created_at: datetime