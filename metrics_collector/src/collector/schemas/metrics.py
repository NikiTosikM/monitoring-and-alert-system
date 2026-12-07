from pydantic import BaseModel, Field


class LoadOnAllElementsSchema(BaseModel):
    cpu_load: float = Field(ge=0, le=100)
    available_ram: float = Field(ge=0, le=100)
    available_disk_memory: float = Field(ge=0, le=100)
