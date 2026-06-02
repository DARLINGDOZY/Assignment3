from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str = ""
    PROJECT_NAME: str = "ASSESSMENT_3"
    API_V1_STR: str = "/api/v1"
    Environment: str = "DEBUG"


# DB URL



# pydantic v2 settings
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

settings = Settings()