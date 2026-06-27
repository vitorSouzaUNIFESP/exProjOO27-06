# Comportamento por Dia da Semana

Implementação do exercício utilizando os padrões de projeto **Strategy** e **Null Object**, em Python.

---

## Como executar

```bash
python main.py
```

Siga as instruções interativas. Não há dependências externas além da biblioteca padrão do Python (≥ 3.10).

---

## Estrutura do projeto

```
comportamento_semana/
├── main.py               # Ponto de entrada / interface com o usuário
├── context.py            # WeekdayContext — seleciona e executa a estratégia
└── strategies/
    ├── __init__.py
    ├── base.py           # DayStrategy — abstração da estratégia (ABC)
    ├── concrete.py       # Estratégias concretas para cada dia da semana
    └── null_strategy.py  # NullStrategy — Null Object Pattern
```

### Componentes

| Componente | Responsabilidade |
|---|---|
| `DayStrategy` (ABC) | Define a interface comum: `execute()` e `priority()` |
| `MondayStrategy` … `SundayStrategy` | Comportamento concreto de cada dia |
| `NullStrategy` | Representa a ausência de estratégia de forma segura |
| `WeekdayContext` | Resolve o dia → estratégia e delega a execução |

---

## Questões de reflexão

### 1. Como evitar verificações repetidas de `None` no código principal?

Usando um dicionário de estratégias (`_STRATEGY_MAP`) cujo método `.get(key, default)` já retorna um objeto padrão quando a chave não existe. O código principal nunca precisa testar `if strategy is None` porque **sempre recebe um objeto válido**.

### 2. Qual padrão representa a ausência de uma estratégia de forma segura?

O **Null Object Pattern**. Em vez de retornar `None`, o seletor retorna uma instância de `NullStrategy`, que implementa a mesma interface (`DayStrategy`) porém com comportamento neutro (mensagem informativa, prioridade "INDEFINIDA").

### 3. Como esse padrão é incorporado à solução?

`NullStrategy` estende `DayStrategy` normalmente. No `WeekdayContext._resolve()`:

```python
return _STRATEGY_MAP.get(day_name.strip().lower(), _NULL)
```

`_NULL` é uma instância única de `NullStrategy`. Qualquer chamada posterior a `strategy.execute()` ou `strategy.priority()` funciona sem nenhuma verificação extra, mantendo o fluxo limpo e seguro.

---

## Exemplos de execução

### Entrada válida

```
=== Comportamento por Dia da Semana ===

Seu nome: Ana
Opções:
  1 - Usar o dia de hoje automaticamente
  2 - Informar um dia manualmente
Escolha (1/2): 2
Digite o dia da semana (ex: quarta-feira): quarta-feira
Informe uma tarefa, meta ou informação adicional: Implementar relatório

Usuário: Ana
Dia consultado: quarta-feira
Prioridade: MÉDIA
Mensagem: Dia de revisão: verifique o andamento da atividade "Implementar relatório".
```

### Entrada inválida (dia não mapeado)

```
=== Comportamento por Dia da Semana ===

Seu nome: Carlos
Opções:
  1 - Usar o dia de hoje automaticamente
  2 - Informar um dia manualmente
Escolha (1/2): 2
Digite o dia da semana (ex: quarta-feira): feriado
Informe uma tarefa, meta ou informação adicional: descansar

Usuário: Carlos
Dia consultado: feriado
Prioridade: INDEFINIDA
Mensagem: Dia não reconhecido ou sem estratégia associada. Nenhuma ação foi executada.
```
