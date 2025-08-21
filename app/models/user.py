from pydantic import BaseModel
from ..util import RecordIDAnnotated, DBDictMixin


TABLE_NAME = 'user'


class UserData(DBDictMixin, BaseModel):
    capacity_per_week: int | None = None
    email: str
    is_admin: bool
    name: str

    class Config:
        arbitrary_types_allowed = True


class User(UserData):
    id: RecordIDAnnotated


class UserCreate(UserData):
    id: str
