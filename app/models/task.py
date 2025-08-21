from pydantic import BaseModel
from datetime import datetime
from .comment import Comment
from ..util import RecordIDAnnotated, DBDictMixin


TABLE_NAME = 'task'


class TaskData(DBDictMixin, BaseModel):
    assignee: RecordIDAnnotated | None = None
    comments: list[Comment]
    created_at: datetime
    description: str | None = None
    due_date: datetime | None = None
    duration: int | None = None
    name: str
    priority: str | None = None
    project: RecordIDAnnotated
    start_date: datetime | None = None
    status: str

    class Config:
        arbitrary_types_allowed = True


class Task(TaskData):
    id: RecordIDAnnotated


class TaskCreate(TaskData):
    id: str
