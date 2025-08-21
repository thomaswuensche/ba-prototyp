import logging
from fastapi import Request
from surrealdb import RecordID
from ..models.project import Project, ProjectData, ProjectCreate, TABLE_NAME


logger = logging.getLogger('uvicorn')


async def get_projects(request: Request) -> list[Project]:
    db = request.app.state.db
    result = await db.select(TABLE_NAME)
    logger.info([Project(**project) for project in result])
    return [Project(**project) for project in result]


async def get_project(request: Request, project_id: str) -> Project:
    db = request.app.state.db
    result = await db.select(RecordID(TABLE_NAME, project_id))
    logger.info(Project(**result))
    return Project(**result)


async def create_project(request: Request, body: ProjectCreate) -> Project:
    db = request.app.state.db
    result = await db.create(RecordID(TABLE_NAME, body.id), body.to_db_dict())
    logger.info(Project(**result))
    return Project(**result)


async def update_project(
    request: Request, project_id: str, body: ProjectData
) -> Project:
    db = request.app.state.db
    result = await db.update(RecordID(TABLE_NAME, project_id), body.to_db_dict())
    logger.info(Project(**result))
    return Project(**result)


async def delete_project(request: Request, project_id: str):
    db = request.app.state.db
    await db.delete(RecordID(TABLE_NAME, project_id))
