from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict



class UserСhatData(BaseModel):
    chat_id: int


class BotConfigSchema(BaseModel):
    token: str


class RedisConfigSchema(BaseModel):
    host: str
    port: int
    db: int
    decode_responses: bool


class Settings(BaseSettings):
    user_chat_data: UserСhatData
    bot: BotConfigSchema
    redis: RedisConfigSchema

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore", env_nested_delimiter="__"
    )


settings = Settings()




