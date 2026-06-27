from abc import ABC, abstractmethod


class DayStrategy(ABC):
    """Abstração base para estratégias de dia da semana."""

    @abstractmethod
    def execute(self, user_input: str) -> str:
        """Executa a ação do dia e retorna a mensagem principal."""
        pass

    @abstractmethod
    def priority(self) -> str:
        """Retorna a prioridade do dia: ALTA, MÉDIA ou BAIXA."""
        pass

    def display(self, user: str, day: str, user_input: str) -> None:
        """Exibe o resultado formatado no terminal."""
        print(f"\nUsuário: {user}")
        print(f"Dia consultado: {day}")
        print(f"Prioridade: {self.priority()}")
        print(f"Mensagem: {self.execute(user_input)}\n")
