from fastapi import APIRouter, Request, status
from ..models.attachment import Attachment, AttachmentData, AttachmentCreate
from ..controllers import attachment_controller as controller

router = APIRouter(prefix='/attachments', tags=['attachments'])


@router.get('/task/{task_id}')
async def get_attachments_on_task(request: Request, task_id: str) -> list[Attachment]:
    return await controller.get_attachments_on_task(request, task_id)


@router.get('/{attachment_id}')
async def get_attachment(request: Request, attachment_id: str) -> Attachment:
    return await controller.get_attachment(request, attachment_id)


@router.post('/', status_code=status.HTTP_201_CREATED)
async def create_attachment(request: Request, body: AttachmentCreate) -> Attachment:
    return await controller.create_attachment(request, body)


@router.put('/{attachment_id}')
async def update_attachment(
    request: Request, attachment_id: str, body: AttachmentData
) -> Attachment:
    return await controller.update_attachment(request, attachment_id, body)


@router.delete('/{attachment_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_attachment(request: Request, attachment_id: str):
    return await controller.delete_attachment(request, attachment_id)
