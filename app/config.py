from functools import lru_cache
from pydantic_settings import BaseSettings

class Settings(BaseSettings):

    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    
    # MONGO_USER: str
    # MONGO_PASSWORD: str
    MONGO_HOST: str
    MONGO_PORT: int
    MONGO_DB: str

    MYSQL_USER: str
    MYSQL_PASSWORD: str
    MYSQL_HOST: str
    MYSQL_PORT: int
    MYSQL_DB: str

    class Config:
        env_file = ".env"

def get_settings():
    return Settings()

# class Settings(BaseSettings):
    # MYSQL_USER: str
    # MYSQL_PASSWORD: str
    # MYSQL_HOST: str
    # MYSQL_PORT: int
    # MYSQL_DB: str

#     class Config:
#         env_file = ".env"

# # cache the settings object
# @lru_cache(maxsize=1)  # maxsize=1 means only one instance is cached
# def get_settings():
#     return Settings()

