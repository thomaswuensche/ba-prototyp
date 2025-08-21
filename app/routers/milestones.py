from fastapi import APIRouter, Request, status
from ..models.milestone import Milestone, MilestoneData, MilestoneCreate
from ..controllers import milestone_controller as controller

router = APIRouter(prefix='/milestones', tags=['milestones'])


@router.get('/')
async def get_milestones(request: Request) -> list[Milestone]:
    return await controller.get_milestones(request)


@router.get('/{milestone_id}')
async def get_milestone(request: Request, milestone_id: str) -> Milestone:
    return await controller.get_milestone(request, milestone_id)


@router.post('/', status_code=status.HTTP_201_CREATED)
async def create_milestone(request: Request, body: MilestoneCreate) -> Milestone:
    return await controller.create_milestone(request, body)


@router.put('/{milestone_id}')
async def update_milestone(
    request: Request, milestone_id: str, body: MilestoneData
) -> Milestone:
    return await controller.update_milestone(request, milestone_id, body)


@router.delete('/{milestone_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_milestone(request: Request, milestone_id: str):
    return await controller.delete_milestone(request, milestone_id)


@router.get('/total-milestone-duration/{milestone_id}')
async def get_total_milestone_duration(request: Request, milestone_id: str) -> int:
    return await controller.get_total_milestone_duration(request, milestone_id)
