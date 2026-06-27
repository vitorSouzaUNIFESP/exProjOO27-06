"""
Comportamento por Dia da Semana
Padrões utilizados: Strategy + Null Object
"""

from context import WeekdayContext


def main() -> None:
    ctx = WeekdayContext()

    print("=== Comportamento por Dia da Semana ===\n")
    user = input("Seu nome: ").strip() or "Usuário"

    print("\nOpções:")
    print("  1 - Usar o dia de hoje automaticamente")
    print("  2 - Informar um dia manualmente")
    choice = input("Escolha (1/2): ").strip()

    if choice == "2":
        day = input("Digite o dia da semana (ex: quarta-feira): ").strip()
    else:
        day = None

    user_input = input("Informe uma tarefa, meta ou informação adicional: ").strip()
    if not user_input:
        user_input = "sem informação adicional"

    if day:
        ctx.run_for_day(user, day, user_input)
    else:
        ctx.run_today(user, user_input)


if __name__ == "__main__":
    main()
