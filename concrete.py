from .base import DayStrategy


class MondayStrategy(DayStrategy):
    def execute(self, user_input: str) -> str:
        return f"Início de semana: organize suas prioridades em torno de \"{user_input}\"."

    def priority(self) -> str:
        return "ALTA"


class TuesdayStrategy(DayStrategy):
    def execute(self, user_input: str) -> str:
        return f"Avance nas tarefas pendentes. Foco em: \"{user_input}\"."

    def priority(self) -> str:
        return "ALTA"


class WednesdayStrategy(DayStrategy):
    def execute(self, user_input: str) -> str:
        return f"Dia de revisão: verifique o andamento da atividade \"{user_input}\"."

    def priority(self) -> str:
        return "MÉDIA"


class ThursdayStrategy(DayStrategy):
    def execute(self, user_input: str) -> str:
        return f"Colabore com alguém da equipe em \"{user_input}\"."

    def priority(self) -> str:
        return "MÉDIA"


class FridayStrategy(DayStrategy):
    def execute(self, user_input: str) -> str:
        return f"Registre o que foi concluído. Não esqueça de: \"{user_input}\"."

    def priority(self) -> str:
        return "MÉDIA"


class SaturdayStrategy(DayStrategy):
    def execute(self, user_input: str) -> str:
        return f"Realize estudo livre ou descanse. Sua meta: \"{user_input}\"."

    def priority(self) -> str:
        return "BAIXA"


class SundayStrategy(DayStrategy):
    def execute(self, user_input: str) -> str:
        return f"Planeje a próxima semana pensando em: \"{user_input}\"."

    def priority(self) -> str:
        return "BAIXA"
