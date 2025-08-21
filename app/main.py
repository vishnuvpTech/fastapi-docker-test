import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.settings import settings
from app.api.v1 import router
from app.db.postgres import init_pg, close_pg
from app.db.mongo import init_mongo, close_mongo
from app.kafka.events import init_kafka, start_consumer, stop_kafka
from app.grpcio.server import start_grpc

grpc_task = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    loop = asyncio.get_event_loop()

    # Init infra
    await init_pg()
    await init_mongo()
    await init_kafka(loop)
    start_consumer(loop)

    # Start gRPC server
    global grpc_task
    grpc_task = start_grpc(loop)

    yield

    # Shutdown
    await stop_kafka()
    await close_mongo()
    await close_pg()
    if grpc_task:
        grpc_task.cancel()

app = FastAPI(title=settings.APP_NAME, lifespan=lifespan)
app.include_router(router, prefix="/api/v1")
