import logging

from collector.schemas.metrics import LoadOnAllElementsSchema
from core.redis import redis_client
from collector.utils.data_format_conversion import conversion_to_json_string


logger = logging.getLogger("__main__")


class MetricsForwared:
    @staticmethod
    def transmission_metric_values(metrics: LoadOnAllElementsSchema):
        metrics_json = conversion_to_json_string(metrics)

        redis_client.publish('metrics', metrics_json)

