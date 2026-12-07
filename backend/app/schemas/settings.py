from pydantic import BaseModel

from app.schemas.common import OrmModel


class SiteSettingCreate(BaseModel):
    key: str
    value: str
    description: str | None = None


class SiteSettingRead(OrmModel):
    id: int
    key: str
    value: str
    description: str | None = None
    created_at: str | None = None
    updated_at: str | None = None
