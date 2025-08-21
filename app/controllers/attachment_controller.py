import logging
from fastapi import Request
from surrealdb import RecordID
from ..models.attachment import Attachment, AttachmentData, AttachmentCreate, TABLE_NAME

logger = logging.getLogger('uvicorn')


async def get_attachments_on_task(request: Request, task_id: str) -> list[Attachment]:
    db = request.app.state.db
    query = (
        "SELECT * FROM type::table($table) WHERE task = type::thing('task', $task_id)"
    )
    vars = {'table': TABLE_NAME, 'task_id': task_id}
    result = await db.query(query, vars)
    logger.info(result)
    return result


async def get_attachment(request: Request, attachment_id: str) -> Attachment:
    db = request.app.state.db
    result = await db.select(RecordID(TABLE_NAME, attachment_id))
    logger.info(Attachment(**result))
    return Attachment(**result)


async def create_attachment(request: Request, body: AttachmentCreate) -> Attachment:
    db = request.app.state.db
    result = await db.create(RecordID(TABLE_NAME, body.id), body.to_db_dict())
    logger.info(Attachment(**result))
    return Attachment(**result)


async def update_attachment(
    request: Request, attachment_id: str, body: AttachmentData
) -> Attachment:
    db = request.app.state.db
    result = await db.update(RecordID(TABLE_NAME, attachment_id), body.to_db_dict())
    logger.info(Attachment(**result))
    return Attachment(**result)


async def delete_attachment(request: Request, attachment_id: str):
    db = request.app.state.db
    await db.delete(RecordID(TABLE_NAME, attachment_id))
