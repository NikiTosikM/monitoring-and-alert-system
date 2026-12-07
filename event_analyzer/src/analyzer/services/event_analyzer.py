from analyzer.schemas.metric import ObtainedMetricsSchema, MetricProblemSchema
from analyzer.schemas.event import EventAnalysisSchema
from config import settings


class EventAnalyzer:
    """
    Сервис анализа полученных метрик.
    """

    @staticmethod
    def analysis_obtained_metrics(
        metrics: ObtainedMetricsSchema,
    ) -> EventAnalysisSchema:

        problems = []

        boundary_values = settings.boundary_values_metrics

        if metrics.cpu_load > boundary_values.cpu:
            problems.append(
                MetricProblemSchema(
                    metric_name="CPU",
                    current_value=metrics.cpu_load,
                    boundary_value=boundary_values.cpu,
                )
            )

        if metrics.available_ram > boundary_values.ram:
            problems.append(
                MetricProblemSchema(
                    metric_name="RAM",
                    current_value=metrics.available_ram,
                    boundary_value=boundary_values.ram,
                )
            )

        if metrics.available_disk_memory > boundary_values.disk:
            problems.append(
                MetricProblemSchema(
                    metric_name="Disk",
                    current_value=metrics.available_disk_memory,
                    boundary_value=boundary_values.disk,
                )
            )

        return EventAnalysisSchema(problems=problems)