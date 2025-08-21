import logging
from fastapi import Request
from surrealdb import RecordID
from ..models.milestone import Milestone, MilestoneData, MilestoneCreate, TABLE_NAME

logger = logging.getLogger('uvicorn')


async def get_milestones(request: Request) -> list[Milestone]:
    db = request.app.state.db
    result = await db.select(TABLE_NAME)
    logger.info([Milestone(**milestone) for milestone in result])
    return [Milestone(**milestone) for milestone in result]


async def get_milestone(request: Request, milestone_id: str) -> Milestone:
    db = request.app.state.db
    result = await db.select(RecordID(TABLE_NAME, milestone_id))
    logger.info(Milestone(**result))
    return Milestone(**result)


async def create_milestone(request: Request, body: MilestoneCreate) -> Milestone:
    db = request.app.state.db
    result = await db.create(RecordID(TABLE_NAME, body.id), body.to_db_dict())
    logger.info(Milestone(**result))
    return Milestone(**result)


async def update_milestone(
    request: Request, milestone_id: str, body: MilestoneData
) -> Milestone:
    db = request.app.state.db
    result = await db.update(RecordID(TABLE_NAME, milestone_id), body.to_db_dict())
    logger.info(Milestone(**result))
    return Milestone(**result)


async def delete_milestone(request: Request, milestone_id: str):
    db = request.app.state.db
    await db.delete(RecordID(TABLE_NAME, milestone_id))


async def get_total_milestone_duration(request: Request, milestone_id: str) -> int:
    db = request.app.state.db
    query = """
        type::thing($table, $milestone_id)
            .{..}
            .{
                id,
                step: <-succeeded_by.{days_between},
                prior_milestone: <-succeeded_by<-milestone.@
            };
    """
    vars = {'table': TABLE_NAME, 'milestone_id': milestone_id}
    result = await db.query(query, vars)
    response = sum_days_between(result)
    logger.info(response)
    return response


def sum_days_between(milestone_node) -> int:
    total = 0
    if milestone_node['step']:
        total += milestone_node['step'][0]['days_between']
    if milestone_node['prior_milestone']:
        total += sum_days_between(milestone_node['prior_milestone'][0])
    logger.info(total)
    return total
