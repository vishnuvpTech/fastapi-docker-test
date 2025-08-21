from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.postgres import session_scope, User
from app.db.mongo import mongo_db
from app.kafka.events import send_event
from app.grpcio.client import hello_call

router = APIRouter()

async def get_session():
    async with session_scope() as s:
        yield s

@router.get("/health")
async def health():
    return {"ok": True}

@router.post("/users")
async def create_user(email: str, session: AsyncSession = Depends(get_session)):
    user = User(email=email)
    session.add(user)
    await session.flush()
    await send_event({"type": "user.created", "id": user.id, "email": user.email})
    return {"id": user.id, "email": user.email}

@router.get("/hello-grpc")
async def hello_grpc(name: str = "World"):
    msg = await hello_call(name)
    return {"message": msg}

@router.get("/mongo-count")
async def mongo_count():
    db = mongo_db()
    n = await db.sample.count_documents({})
    return {"count": n}
