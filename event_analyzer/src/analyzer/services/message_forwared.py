from core.redis import redis_client


class MessageForwared:

    @staticmethod
    def transmission_metric_values(message: str):
        redis_client.publish('messages', message)

