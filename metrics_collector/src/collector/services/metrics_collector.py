from psutil import cpu_percent, virtual_memory, disk_usage

from collector.schemas.metrics import LoadOnAllElementsSchema


class MetricsCollector:
    @staticmethod
    def cpu_load_collection() -> float:
        load: float = cpu_percent(interval=30)

        return load

    @staticmethod
    def available_ram() -> float:
        load: float = virtual_memory().percent

        return load

    @staticmethod
    def available_disk_memory() -> float:
        load: float = disk_usage("/").percent

        return load

    @classmethod
    def combining_metrics(cls) -> LoadOnAllElementsSchema:
        cpu_load: int = cls.cpu_load_collection()
        available_ram: int = cls.available_ram()
        available_disk_memory: int = cls.available_disk_memory()

        return LoadOnAllElementsSchema(
            cpu_load=cpu_load, 
            available_ram=available_ram, 
            available_disk_memory=available_disk_memory
        )