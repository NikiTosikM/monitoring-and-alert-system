from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict




class BoundaryValuesMetricsSchema(BaseModel):
    """
    Граничные значения, при превышение которых отправляется уведомление
    Измеряется в процентах
    """

    cpu: int = Field(ge=0, le=100)
    ram: int = Field(ge=0, le=100)
    disk: int = Field(ge=0, le=100)


class RedisConfigSchema(BaseModel):
    host: str
    port: int
    db: int
    decode_responses: bool


class Settings(BaseSettings):
    boundary_values_metrics: BoundaryValuesMetricsSchema

    redis: RedisConfigSchema

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore", env_nested_delimiter="__"
    )


settings = Settings()




