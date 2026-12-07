from analyzer.schemas.event import EventAnalysisSchema



ERROR_MESSAGES = {
        "CPU": "⚠️ Превышена допустимая нагрузка CPU: {current_value}% (норма: {boundary_value}%).",
        "RAM": "⚠️ Превышено использование оперативной памяти: {current_value}% (норма: {boundary_value}%).",
        "Disk": "⚠️ Превышено использование дискового пространства: {current_value}% (норма: {boundary_value}%).",
    }


class MessageGenerator:
    """
    Генерирует сообщение на основе обнаруженных проблем.
    """

    @classmethod
    def generate_message(cls, analysis: EventAnalysisSchema) -> str:
        """
        Формирует единое сообщение из обнаруженных проблем.
        """

        if not analysis.has_problems:
            return ""

        messages = []

        for problem in analysis.problems:
            template = ERROR_MESSAGES.get(problem.metric_name)

            if template is None:
                continue

            message = template.format(
                current_value=problem.current_value,
                boundary_value=problem.boundary_value,
            )

            messages.append(message)

        return "\n".join(messages)