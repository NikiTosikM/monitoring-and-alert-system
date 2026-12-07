import asyncio
import logging

from analyzer.services.redis_collector import redis_collector
from analyzer.services.event_analyzer import EventAnalyzer
from analyzer.services.message_generator import MessageGenerator
from analyzer.schemas.metric import ObtainedMetricsSchema
from analyzer.services.message_forwared import MessageForwared


logging.basicConfig(level=logging.INFO)


def main():
    for message in redis_collector.collect_events():

        try:
            metrics = ObtainedMetricsSchema.model_validate_json(message)

            analysis = EventAnalyzer.analysis_obtained_metrics(metrics)

            notification = MessageGenerator.generate_message(analysis)

            if notification:
                MessageForwared.transmission_metric_values(notification)

        except Exception as error:
            logging.error(f"Ошибка обработки метрик: {error}")


if __name__ == "__main__":
    main()