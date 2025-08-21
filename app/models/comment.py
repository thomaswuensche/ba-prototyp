from pydantic import BaseModel
from datetime import datetime
from ..util import RecordIDAnnotated, DBDictMixin


TABLE_NAME = 'comment'


class CommentData(DBDictMixin, BaseModel):
    author: RecordIDAnnotated
    content: str
    replies: list[object] | None = None
    task: RecordIDAnnotated
    timestamp: datetime

    class Config:
        arbitrary_types_allowed = True
        extra = 'allow'


class Comment(CommentData):
    id: RecordIDAnnotated


class CommentCreate(CommentData):
    id: str


class ReplyInput(BaseModel):
    user_id: str
    content: str
