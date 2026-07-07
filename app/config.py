from pydantic_settings import BaseSettings

class Setting(BaseSettings):
    BUCKET_SECRET_ACCESS_KEY: str
    BUCKET_ACCESS_KEY_ID: str
    BUCKET_ENDPOINT_URL: str
    BUCKET_NAME: str
    
    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "ignore"

settings = Setting()