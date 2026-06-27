from .base import DayStrategy


class NullStrategy(DayStrategy):
    """
    Null Object Pattern: representa a ausência de uma estratégia de forma segura.
    Evita verificações de None no código principal e nunca interrompe a execução.
    """

    def execute(self, user_input: str) -> str:
        return "Dia não reconhecido ou sem estratégia associada. Nenhuma ação foi executada."

    def priority(self) -> str:
        return "INDEFINIDA"
