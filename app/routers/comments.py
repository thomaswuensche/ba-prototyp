from fastapi import APIRouter, Request, status
from ..models.comment import Comment, CommentData, CommentCreate, ReplyInput
from ..controllers import comment_controller as controller

router = APIRouter(prefix='/comments', tags=['comments'])


@router.get('/task/{task_id}')
async def get_comments_on_task(request: Request, task_id: str):
    return await controller.get_comments_on_task(request, task_id)


@router.post('/', status_code=status.HTTP_201_CREATED)
async def add_comment(request: Request, body: CommentCreate) -> Comment:
    return await controller.add_comment(request, body)


@router.put('/{comment_id}')
async def update_comment(
    request: Request, comment_id: str, body: CommentData
) -> Comment:
    return await controller.update_comment(request, comment_id, body)


@router.delete('/{comment_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_comment(request: Request, comment_id: str):
    return await controller.delete_comment(request, comment_id)


@router.get('/replies/{comment_id}')
async def get_replies_to_comment(request: Request, comment_id: str):
    return await controller.get_replies_to_comment(request, comment_id)


@router.post('/replies/{comment_id}', status_code=status.HTTP_201_CREATED)
async def add_reply_to_comment(request: Request, comment_id: str, body: ReplyInput):
    return await controller.add_reply_to_comment(request, comment_id, body)
