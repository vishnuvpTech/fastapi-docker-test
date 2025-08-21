import asyncio, json
from aiokafka import AIOKafkaProducer, AIOKafkaConsumer
from app.settings import settings

producer: AIOKafkaProducer | None = None
consumer_task: asyncio.Task | None = None

async def init_kafka(loop: asyncio.AbstractEventLoop):
    global producer
    producer = AIOKafkaProducer(
        loop=loop, bootstrap_servers=settings.KAFKA_BOOTSTRAP,
        value_serializer=lambda v: json.dumps(v).encode()
    )
    await producer.start()

async def stop_kafka():
    global producer, consumer_task
    if consumer_task:
        consumer_task.cancel()
        with contextlib.suppress(asyncio.CancelledError):
            await consumer_task
    if producer:
        await producer.stop()

async def send_event(payload: dict):
    assert producer is not None, "Kafka producer not initialized"
    await producer.send_and_wait(settings.KAFKA_TOPIC_OUT, payload)

async def _consume_loop():
    consumer = AIOKafkaConsumer(
        settings.KAFKA_TOPIC_IN,
        bootstrap_servers=settings.KAFKA_BOOTSTRAP,
        group_id=settings.KAFKA_GROUP,
        value_deserializer=lambda v: json.loads(v.decode()),
        enable_auto_commit=True,
        auto_offset_reset="earliest",
    )
    await consumer.start()
    try:
        async for msg in consumer:
            # TODO: handle your inbound event
            print(f"[Kafka] Got: {msg.value}")
            # e.g., persist to Mongo or Postgres, trigger business logic, etc.
    finally:
        await consumer.stop()

def start_consumer(loop: asyncio.AbstractEventLoop):
    global consumer_task
    consumer_task = loop.create_task(_consume_loop())
