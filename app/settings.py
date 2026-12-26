from pydantic_settings import BaseSettings , SettingsConfigDict
from dotenv import load_dotenv 
import os


class Settings(BaseSettings):

    model_config = SettingsConfigDict(env_file=".env",extra="ignore")

    db_host: str = os.getenv("DB_HOST")
    db_port: int =os.getenv("DB_PORT")
    db_user: str = os.getenv("DB_USER")

    db_password: str = os.getenv("DB_PASSWORD")
    db_name: str = os.getenv("DATABASE")
    db_pool_size: int = 5 

    log_json: bool = False
    log_level: str = "INFO"

settings= Settings()



