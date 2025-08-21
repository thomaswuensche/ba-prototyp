import logging
from fastapi import Request
from surrealdb import RecordID
from ..models.task import Task, TaskData, TaskCreate, TABLE_NAME

logger = logging.getLogger('uvicorn')


async def get_tasks(request: Request) -> list[Task]:
    db = request.app.state.db
    result = await db.select(TABLE_NAME)
    logger.info([Task(**task) for task in result])
    return [Task(**task) for task in result]


async def get_task(request: Request, task_id: str) -> Task:
    db = request.app.state.db
    result = await db.select(RecordID(TABLE_NAME, task_id))
    logger.info(Task(**result))
    return Task(**result)


async def create_task(request: Request, body: TaskCreate) -> Task:
    db = request.app.state.db
    result = await db.create(RecordID(TABLE_NAME, body.id), body.to_db_dict())
    logger.info(Task(**result))
    return Task(**result)


async def update_task(request: Request, task_id: str, body: TaskData) -> Task:
    db = request.app.state.db
    result = await db.update(RecordID(TABLE_NAME, task_id), body.to_db_dict())
    logger.info(Task(**result))
    return Task(**result)


async def delete_task(request: Request, task_id: str):
    db = request.app.state.db
    await db.delete(RecordID(TABLE_NAME, task_id))


async def create_task_dependency(
    request: Request, task_in_id: str, task_out_id: str, is_blocker: bool, pause: int
):
    db = request.app.state.db
    body = {
        'in': RecordID(TABLE_NAME, task_in_id),
        'out': RecordID(TABLE_NAME, task_out_id),
        'is_blocker': is_blocker,
        'pause': pause,
    }
    result = await db.insert_relation('depends_on', body)
    logger.info(result)
    return result


async def get_max_dependency_duration(request: Request, task_id: str) -> int:
    db = request.app.state.db
    query = """
        type::thing($table, $task_id)
            .{..+path+inclusive}
            (->depends_on->task)
            .map(|$arr|
                $arr.map(|$t| $t.duration).reduce(|$d1,$d2| $d1+$d2)
            )
            .max();
    """
    vars = {'table': TABLE_NAME, 'task_id': task_id}
    result = await db.query(query, vars)
    logger.info(int(result))
    return int(result)
