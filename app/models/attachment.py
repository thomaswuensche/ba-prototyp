from pydantic import BaseModel
from datetime import datetime
from ..util import RecordIDAnnotated, DBDictMixin


TABLE_NAME = 'attachment'


class AttachmentData(DBDictMixin, BaseModel):
    created_at: datetime
    name: str
    task: RecordIDAnnotated
    updated_at: datetime

    class Config:
        arbitrary_types_allowed = True
        extra = 'allow'


class Attachment(AttachmentData):
    id: RecordIDAnnotated


class AttachmentCreate(AttachmentData):
    id: str
