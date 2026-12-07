from pydantic import BaseModel, Field


class ObtainedMetricsSchema(BaseModel):
    """
    Полученные метрики сервера.
    Значения указываются в процентах.
    """

    cpu_load: float = Field(ge=0, le=100)
    available_ram: float = Field(ge=0, le=100)
    available_disk_memory: float = Field(ge=0, le=100)


class MetricProblemSchema(BaseModel):
    """
    Информация о проблеме с конкретной метрикой.
    """

    metric_name: str
    current_value: float
    boundary_value: int