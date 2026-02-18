from pymongo import MongoClient
from .config import get_settings

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

client = None
sql_client = None
Base = None

def get_mongo_client():
    global client
    settings = get_settings()
    # uri = f"mongodb://{settings.MONGO_USER}:{settings.MONGO_PASSWORD}" \
    #       f"@{settings.MONGO_HOST}:{settings.MONGO_PORT}/{settings.MONGO_DB}"
    # uri = f"mongodb://{settings.MONGO_HOST}:{settings.MONGO_PORT}/{settings.MONGO_DB}"
    uri = f"mongodb://{settings.MONGO_HOST}:{settings.MONGO_PORT}"
    client = MongoClient(uri)
    # mongodb = client[settings.MONGO_DATABASE]
    # # Send a ping to confirm a successful connection
    try:
        client.admin.command('ping')
        print(f"Successfully connected to MongoDB!: {client[get_settings().MONGO_DB]}")
    except Exception as e:
        print(f"Error while connecting to mongo: {e}")

    print(f"client: {client}")
    return client

def get_mongo_db():
    if client is None:
        get_mongo_client()
        print(f"conneted")
    db = client[get_settings().MONGO_DB]
    return db



def sql_client():
    global sql_client,Base
    settings = get_settings()
    DATABASE_URL = f"mysql+pymysql://{settings.MYSQL_USER}:{settings.MYSQL_PASSWORD}" \
               f"@{settings.MYSQL_HOST}:{settings.MYSQL_PORT}/{settings.MYSQL_DB}"

    engine = create_engine(
        DATABASE_URL,
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=20,
    )

    sql_client = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base = declarative_base()


# Dependency for FastAPI routes
def get_sql_db():
    db = sql_client()
    try:
        yield db
    finally:
        db.close()


## ASyn DB features
_async_client = None
async_db = None
from motor.motor_asyncio import AsyncIOMotorClient
async def async_connect_to_mongo():
    global _async_client, async_db
    settings = get_settings()
    DATABASE_NAME = settings.MONGO_DB
    uri = f"mongodb://{settings.MONGO_HOST}:{settings.MONGO_PORT}"
    # client = MongoClient(uri)
    if _async_client is None:
        _async_client = AsyncIOMotorClient(uri, maxPoolSize=20, serverselectiontimeoutms=60000)
        async_db = _async_client[DATABASE_NAME]
        print(f"async_db: {async_db}")
        # Optionally: run a ping to verify connection
        await _async_client.admin.command("ping")
        print(f"Async mongo connection established")

async def async_close_mongo_connection():
    global _async_client
    if _async_client is not None:
        _async_client.close()
        _async_client = None


def async_mongo_db():
    if _async_client is None:
        async_connect_to_mongo()
        print(f"async conneted")
    as_db = _async_client[get_settings().MONGO_DB]
    return as_db