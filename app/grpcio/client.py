import grpc
from app.grpcio import hello_pb2, hello_pb2_grpc
from app.settings import settings

async def hello_call(name: str) -> str:
    async with grpc.aio.insecure_channel(settings.GRPC_TARGET) as channel:
        stub = hello_pb2_grpc.GreeterStub(channel)
        resp = await stub.SayHello(hello_pb2.HelloRequest(name=name))
        return resp.message
