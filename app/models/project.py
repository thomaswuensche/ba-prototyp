from pydantic import BaseModel
from datetime import datetime
from ..util import RecordIDAnnotated, DBDictMixin


TABLE_NAME = 'project'


class ProjectData(DBDictMixin, BaseModel):
    created_at: datetime
    description: str | None = None
    name: str
    owner: RecordIDAnnotated
    specifications: object | None = None
    status: str

    class Config:
        arbitrary_types_allowed = True


class Project(ProjectData):
    id: RecordIDAnnotated


class ProjectCreate(ProjectData):
    id: str
