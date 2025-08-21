import logging
from fastapi import Request
from surrealdb import RecordID
from datetime import datetime
from ..models.comment import Comment, CommentData, CommentCreate, ReplyInput, TABLE_NAME

logger = logging.getLogger('uvicorn')


async def get_comments_on_task(request: Request, task_id: str):
    db = request.app.state.db
    query = (
        "SELECT * FROM type::table($table) WHERE task = type::thing('task', $task_id)"
    )
    vars = {'table': TABLE_NAME, 'task_id': task_id}
    result = await db.query(query, vars)
    logger.info(result)
    return result


async def add_comment(request: Request, body: CommentCreate) -> Comment:
    db = request.app.state.db
    result = await db.create(RecordID(TABLE_NAME, body.id), body.to_db_dict())
    logger.info(Comment(**result))
    return Comment(**result)


async def update_comment(
    request: Request, comment_id: str, body: CommentData
) -> Comment:
    db = request.app.state.db
    result = await db.update(RecordID(TABLE_NAME, comment_id), body.to_db_dict())
    logger.info(Comment(**result))
    return Comment(**result)


async def delete_comment(request: Request, comment_id: str):
    db = request.app.state.db
    await db.delete(RecordID(TABLE_NAME, comment_id))


async def get_replies_to_comment(request: Request, comment_id: str):
    db = request.app.state.db
    query = 'SELECT VALUE replies FROM ONLY type::thing($table, $comment_id);'
    vars = {'table': TABLE_NAME, 'comment_id': comment_id}
    result = await db.query(query, vars)
    logger.info(result)
    return result


async def add_reply_to_comment(request: Request, comment_id: str, body: ReplyInput):
    data = {
        'author': RecordID('user', body.user_id),
        'reply': body.content,
        'timestamp': datetime.now(),
    }
    db = request.app.state.db
    query = """
        LET $replies = (SELECT VALUE replies FROM ONLY type::thing($table, $comment_id));
        UPDATE type::thing($table, $comment_id) SET replies = $replies.append($data);
    """
    vars = {
        'table': TABLE_NAME,
        'comment_id': comment_id,
        'data': data,
    }
    await db.query(query, vars)
    logger.info(f'Added reply to comment {comment_id}')
    return f'Added reply to comment {comment_id}'
