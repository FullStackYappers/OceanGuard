from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "OceanGuard"
    debug: bool = True
    secret_key: str = "Ocean" #change this
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 1440
    database_url: str = "sqlite+aiosqlite:///./oceanguard.db"
    aisstream_api_key: str = ""
    firebase_api_key: str = ""

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()