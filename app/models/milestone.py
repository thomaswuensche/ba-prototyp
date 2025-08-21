from pydantic import BaseModel, Field
from datetime import datetime
from ..util import RecordIDAnnotated, DBDictMixin


TABLE_NAME = 'milestone'


class MilestoneData(DBDictMixin, BaseModel):
    date: datetime
    description: str | None = None
    name: str
    project: RecordIDAnnotated
    status: str

    class Config:
        arbitrary_types_allowed = True


class Milestone(MilestoneData):
    id: RecordIDAnnotated


class MilestoneCreate(MilestoneData):
    id: str
