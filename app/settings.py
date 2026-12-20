from pydantic_settings import BaseSettings , SettingsConfigDict

class Settings(BaseSettings):

    model_config = SettingsConfigDict(env_file=".env",)

    db_host: str = "127.0.0.1"
    db_port: int = 3310
    db_user: str = "url_shortner"

    db_password: str = "url_shortner"
    db_name: str = "url_shortner"
    db_pool_size: int = 5 

    log_json: bool = False
    log_level: str = "INFO"

settings= Settings()



