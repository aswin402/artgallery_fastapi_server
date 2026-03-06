from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "FastAPI App"
    
    environment: str = "developement"
    log_level: str = "INFO"
    database_url: str ="postgresql+asyncpg://postgres:402502@localhost:5432/artgalleryfastapi"
  
    model_config = SettingsConfigDict(
            env_file=".env",
            case_sensitive=False,
        )
  


settings = Settings()