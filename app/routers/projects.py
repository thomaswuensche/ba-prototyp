from fastapi import APIRouter, Request, status
from ..models.project import Project, ProjectData, ProjectCreate
from ..controllers import project_controller as controller

router = APIRouter(prefix='/projects', tags=['projects'])


@router.get('/')
async def get_projects(request: Request) -> list[Project]:
    return await controller.get_projects(request)


@router.get('/{project_id}')
async def get_project(request: Request, project_id: str) -> Project:
    return await controller.get_project(request, project_id)


@router.post('/', status_code=status.HTTP_201_CREATED)
async def create_project(request: Request, body: ProjectCreate) -> Project:
    return await controller.create_project(request, body)


@router.put('/{project_id}')
async def update_project(
    request: Request, project_id: str, body: ProjectData
) -> Project:
    return await controller.update_project(request, project_id, body)


@router.delete('/{project_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(request: Request, project_id: str):
    return await controller.delete_project(request, project_id)
