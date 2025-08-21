# python -m grpc_tools.protoc \
#   -I app/grpcio/proto \
#   --python_out=app/grpcio --grpc_python_out=app/grpcio \
#   app/grpcio/proto/hello.proto


import asyncio
import grpc
from app.grpcio import hello_pb2, hello_pb2_grpc
from app.settings import settings

class GreeterServicer(hello_pb2_grpc.GreeterServicer):
    async def SayHello(self, request, context):
        return hello_pb2.HelloReply(message=f"Hello, {request.name}!")

async def serve_grpc():
    server = grpc.aio.server()
    hello_pb2_grpc.add_GreeterServicer_to_server(GreeterServicer(), server)
    server.add_insecure_port(settings.GRPC_BIND)
    await server.start()
    await server.wait_for_termination()

def start_grpc(loop: asyncio.AbstractEventLoop):
    return loop.create_task(serve_grpc())
