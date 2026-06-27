from datetime import datetime
from strategies import (
    DayStrategy,
    MondayStrategy,
    TuesdayStrategy,
    WednesdayStrategy,
    ThursdayStrategy,
    FridayStrategy,
    SaturdayStrategy,
    SundayStrategy,
    NullStrategy,
)

# Mapeamento de nomes de dias (PT e EN) para estratégias concretas
_STRATEGY_MAP: dict[str, DayStrategy] = {
    # Português
    "segunda-feira": MondayStrategy(),
    "segunda":       MondayStrategy(),
    "terça-feira":   TuesdayStrategy(),
    "terca-feira":   TuesdayStrategy(),
    "terça":         TuesdayStrategy(),
    "terca":         TuesdayStrategy(),
    "quarta-feira":  WednesdayStrategy(),
    "quarta":        WednesdayStrategy(),
    "quinta-feira":  ThursdayStrategy(),
    "quinta":        ThursdayStrategy(),
    "sexta-feira":   FridayStrategy(),
    "sexta":         FridayStrategy(),
    "sábado":        SaturdayStrategy(),
    "sabado":        SaturdayStrategy(),
    "domingo":       SundayStrategy(),
    # Inglês (índice por weekday number para uso interno)
    "monday":        MondayStrategy(),
    "tuesday":       TuesdayStrategy(),
    "wednesday":     WednesdayStrategy(),
    "thursday":      ThursdayStrategy(),
    "friday":        FridayStrategy(),
    "saturday":      SaturdayStrategy(),
    "sunday":        SundayStrategy(),
}

# Mapa de weekday() → nome em português
_WEEKDAY_PT = {
    0: "segunda-feira",
    1: "terça-feira",
    2: "quarta-feira",
    3: "quinta-feira",
    4: "sexta-feira",
    5: "sábado",
    6: "domingo",
}

_NULL = NullStrategy()


class WeekdayContext:
    """Seleciona e executa a estratégia adequada ao dia da semana."""

    @staticmethod
    def _resolve(day_name: str) -> DayStrategy:
        """Retorna a estratégia para o dia ou NullStrategy se não encontrado."""
        return _STRATEGY_MAP.get(day_name.strip().lower(), _NULL)

    @staticmethod
    def current_day_name() -> str:
        """Retorna o nome (PT) do dia atual da semana."""
        return _WEEKDAY_PT[datetime.now().weekday()]

    def run_today(self, user: str, user_input: str) -> None:
        """Executa a estratégia do dia atual."""
        day = self.current_day_name()
        strategy = self._resolve(day)
        strategy.display(user, day, user_input)

    def run_for_day(self, user: str, day_name: str, user_input: str) -> None:
        """Executa a estratégia de um dia informado manualmente."""
        strategy = self._resolve(day_name)
        strategy.display(user, day_name, user_input)
