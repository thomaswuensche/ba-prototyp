import logging
from fastapi import Request
from surrealdb import RecordID
from ..models.user import User, UserData, UserCreate, TABLE_NAME


logger = logging.getLogger('uvicorn')


async def get_users(request: Request) -> list[User]:
    db = request.app.state.db
    result = await db.select(TABLE_NAME)
    logger.info([User(**user) for user in result])
    return [User(**user) for user in result]


async def get_user(request: Request, user_id: str) -> User:
    db = request.app.state.db
    result = await db.select(RecordID(TABLE_NAME, user_id))
    logger.info(User(**result))
    return User(**result)


async def create_user(request: Request, body: UserCreate) -> User:
    db = request.app.state.db
    result = await db.create(RecordID(TABLE_NAME, body.id), body.to_db_dict())
    logger.info(User(**result))
    return User(**result)


async def update_user(request: Request, user_id: str, body: UserData) -> User:
    db = request.app.state.db
    result = await db.update(RecordID(TABLE_NAME, user_id), body.to_db_dict())
    logger.info(User(**result))
    return User(**result)


async def delete_user(request: Request, user_id: str):
    db = request.app.state.db
    await db.delete(RecordID(TABLE_NAME, user_id))
