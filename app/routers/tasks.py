from fastapi import APIRouter, Request, status
from ..models.task import Task, TaskData, TaskCreate
from ..controllers import task_controller as controller

router = APIRouter(prefix='/tasks', tags=['tasks'])


@router.get('/')
async def get_tasks(request: Request) -> list[Task]:
    return await controller.get_tasks(request)


@router.get('/{task_id}')
async def get_task(request: Request, task_id: str) -> Task:
    return await controller.get_task(request, task_id)


@router.post('/', status_code=status.HTTP_201_CREATED)
async def create_task(request: Request, body: TaskCreate) -> Task:
    return await controller.create_task(request, body)


@router.put('/{task_id}')
async def update_task(request: Request, task_id: str, body: TaskData) -> Task:
    return await controller.update_task(request, task_id, body)


@router.delete('/{task_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(request: Request, task_id: str):
    return await controller.delete_task(request, task_id)


@router.post('/dependency/', status_code=status.HTTP_201_CREATED)
async def create_task_dependency(
    request: Request, task_in_id: str, task_out_id: str, is_blocker: bool, pause: int
):
    return await controller.create_task_dependency(
        request, task_in_id, task_out_id, is_blocker, pause
    )


@router.get('/max-dependency-duration/{task_id}')
async def get_max_dependency_duration(request: Request, task_id: str) -> int:
    return await controller.get_max_dependency_duration(request, task_id)
