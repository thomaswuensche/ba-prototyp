from fastapi import APIRouter, Request, status
from ..models.user import User, UserData, UserCreate
from ..controllers import user_controller as controller

router = APIRouter(prefix='/users', tags=['users'])


@router.get('/')
async def get_users(request: Request) -> list[User]:
    return await controller.get_users(request)


@router.get('/{user_id}')
async def get_user(request: Request, user_id: str) -> User:
    return await controller.get_user(request, user_id)


@router.post('/', status_code=status.HTTP_201_CREATED)
async def create_user(request: Request, body: UserCreate) -> User:
    return await controller.create_user(request, body)


@router.put('/{user_id}')
async def update_user(request: Request, user_id: str, body: UserData) -> User:
    return await controller.update_user(request, user_id, body)


@router.delete('/{user_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(request: Request, user_id: str):
    return await controller.delete_user(request, user_id)
