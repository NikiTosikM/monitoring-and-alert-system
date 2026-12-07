from pydantic import BaseModel, Field


from analyzer.schemas.metric import MetricProblemSchema

class EventAnalysisSchema(BaseModel):
    """
    Результат анализа полученных метрик.
    """

    problems: list[MetricProblemSchema] = Field(default_factory=list)

    @property
    def has_problems(self) -> bool:
        return bool(self.problems)