import logging
from fastapi import FastAPI
from contextlib import asynccontextmanager
from surrealdb import AsyncSurreal

from . import credentials
from .routers import users, tasks, milestones, comments, projects, attachments

# Configure the Uvicorn logger for app-level messages
logger = logging.getLogger('uvicorn')
logger.setLevel(logging.INFO)

# Create a single async SurrealDB client (WebSocket URL from credentials)
surreal_connection = AsyncSurreal(f'ws://{credentials.url}')


@asynccontextmanager
async def lifespan(app: FastAPI):
    # App startup/shutdown hook: open DB connection on startup, close on shutdown
    try:
        # Authenticate and select namespace/database
        await surreal_connection.signin(
            {'username': credentials.username, 'password': credentials.password}
        )
        await surreal_connection.use(credentials.ns, credentials.db_name)
        # Expose the DB client on app.state for routers to use
        app.state.db = surreal_connection
        logger.info(
            f'connected to surrealdb instance at {credentials.url} with database {credentials.ns}/{credentials.db_name}'
        )
    except ConnectionRefusedError:
        # Handle connection failures gracefully
        logger.error(f'Connection to {credentials.url} refused')
    yield
    # Always close the DB connection on shutdown
    await surreal_connection.close()


# Initialize FastAPI with the lifespan manager
app = FastAPI(lifespan=lifespan)

# Mount feature routers
app.include_router(projects.router)
app.include_router(tasks.router)
app.include_router(comments.router)
app.include_router(milestones.router)
app.include_router(users.router)
app.include_router(attachments.router)


@app.get('/')
async def get_root():
    # Simple root endpoint
    return 'Welcome to a SurrealDB PM Backend'
