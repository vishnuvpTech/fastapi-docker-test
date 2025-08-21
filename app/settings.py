from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "fastapi-microservice"
    HTTP_HOST: str = "0.0.0.0"
    HTTP_PORT: int = 8000

    # Postgres
    PG_USER: str = "app"
    PG_PASSWORD: str = "app"
    PG_HOST: str = "postgres"
    PG_PORT: int = 5432
    PG_DB: str = "appdb"

    # Mongo
    MONGO_URI: str = "mongodb://mongo:27017"
    MONGO_DB: str = "appdb"

    # Kafka
    KAFKA_BOOTSTRAP: str = "kafka:9092"
    KAFKA_TOPIC_IN: str = "inbound.events"
    KAFKA_TOPIC_OUT: str = "outbound.events"
    KAFKA_GROUP: str = "app-consumer"

    # gRPC
    GRPC_BIND: str = "0.0.0.0:50051"  # server bind
    GRPC_TARGET: str = "localhost:50051"  # client target (for demo)

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
