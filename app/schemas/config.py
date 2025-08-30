from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    database_user_name:str
    database_password: Optional[str] = ''
    database_host:str
    database_port:str
    database_name:str

    secret_key: str
    algorithm: str
    access_token_expire_minutes: int


settings = Settings()