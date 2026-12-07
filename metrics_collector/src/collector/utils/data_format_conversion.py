from pydantic import BaseModel


def conversion_to_json_string(metrics_data: BaseModel) -> str:
    json_data: str = metrics_data.model_dump_json()

    return json_data