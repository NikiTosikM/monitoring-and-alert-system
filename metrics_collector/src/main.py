import logging

from collector.services.metrics_collector import MetricsCollector
from collector.services.metrics_forwared import MetricsForwared
from core.scheduler import scheduler


logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)


logging.getLogger("apscheduler").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)


def main():
    metrics = MetricsCollector.combining_metrics()

    MetricsForwared.transmission_metric_values(metrics)


try:
    logger.info("Запущен Metrics Collector")

    scheduler.add_job(main, "interval", seconds=60)

    scheduler.start()
except Exception as error:
    logger.error("Произошла ошибка: %s", error)
