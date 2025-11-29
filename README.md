# Orçamento Familiar – Design Patterns em Python

Trabalho 04 - Design Patterns  
Disciplina: Linguagem de Programação e Paradigmas  

## Autores

- PEDRO HENRIQUE SCHEIDT (@HSP303)

---

## Justificativa da linguagem

A linguagem escolhida foi **Python 3** porque:

- Possui sintaxe simples e expressiva, facilitando o foco em **Design Patterns**.
- Oferece suporte direto a orientação a objetos e classes abstratas (`abc.ABC`).
- Integra-se bem com o **pytest**, permitindo criar testes automatizados com pouca configuração.
- É fácil de executar via linha de comando, atendendo ao requisito de um **menu/CLI**.

---

## Problema do domínio

O sistema implementa um **orçamento familiar**, permitindo:

- Definir a **renda mensal**.
- Criar **categorias** de gastos (Essenciais, Desejos, Mercado, Lazer, Poupança etc.).
- Definir **metas de gasto** por categoria.
- Registrar **lançamentos** (despesas) por categoria.
- Emitir **alertas** quando uma categoria ultrapassa a meta.
- Aplicar **regras de desconto e cashback** sobre lançamentos.

Objetivo: mostrar o uso de padrões de projeto no contexto de **Orçamento Familiar (categorias, metas, alertas)** com estratégias de planejamento (50-30-20, envelopes, zero-base) e regras flexíveis de desconto/cashback.

---

## Padrões de projeto utilizados

### 1. Strategy – Métodos de rateio/planejamento

**Motivação:** diferentes formas de distribuir a renda entre categorias (50-30-20, envelopes, zero-base) sem alterar o código de domínio.

- **Context**: `BudgetPlanner`
- **Strategy (interface)**: `PlanningStrategy`
- **ConcreteStrategy**:
  - `FiftyThirtyTwentyStrategy` (50% Essenciais, 30% Desejos, 20% Poupança)
  - `EnvelopesStrategy` (percentuais por categoria)
  - `ZeroBasedStrategy` (alocações que somam a renda)

O `BudgetPlanner` recebe um `Budget` e uma `PlanningStrategy` e permite trocar a estratégia em tempo de execução via `set_strategy`.

### 2. Observer – Alertas quando categoria ultrapassa meta

**Motivação:** disparar alertas sempre que uma categoria estourar a meta, sem acoplar o orçamento a um tipo específico de notificação.

- **Subject**: `BudgetNotifier`
- **Observer (interface)**: `BudgetObserver`
- **ConcreteObserver**: `ConsoleAlertObserver`
- **Evento**: `BudgetEvent` (tipo + payload)

Quando `Budget.add_transaction` detecta que `spent > goal`, cria um `BudgetEvent` do tipo `CATEGORY_GOAL_EXCEEDED` e chama `notifier.notify(event)`.  
O `ConsoleAlertObserver` imprime o alerta no console.

### 3. Decorator – Regras de cashback e descontos em lançamentos

**Motivação:** aplicar múltiplas regras (desconto, cashback) em um mesmo lançamento, de forma combinável, sem explosão de subclasses.

- **Component (interface)**: `TransactionProcessor`
- **ConcreteComponent**: `SimpleTransactionProcessor`
- **Decorator (abstrato)**: `TransactionProcessorDecorator`
- **ConcreteDecorator**:
  - `PercentageDiscountDecorator` (desconto percentual)
  - `CashbackDecorator` (cashback percentual)

Os decoradores podem ser empilhados:

```python
processor = SimpleTransactionProcessor()
processor = PercentageDiscountDecorator(processor, 10.0)  # 10% desconto
processor = CashbackDecorator(processor, 5.0)             # 5% cashback
tx_final = processor.process(tx_original)
```



## Estrutura de pastas

```text
domain/      # Entidades de domínio (Budget, Category, Transaction)
strategies/  # Strategy + ConcreteStrategies de planejamento
observers/   # Observer + Notifier + Observers concretos
decorators/  # Component/Decorator + decoradores de lançamento
factory/     # Factory Method para Strategy
infra/       # Configurações da aplicação (AppConfig)
app/         # CLI (menu principal)
tests/       # Testes automatizados (pytest)


## Futuras extensões

Algumas possíveis evoluções do projeto:

### Persistência de dados

- Salvar e carregar orçamento, categorias e lançamentos (por exemplo, em JSON ou SQLite).
- Permitir retomar um orçamento anterior ao iniciar a aplicação.

### Estratégias configuráveis

- Permitir que o usuário cadastre, via menu, os percentuais da estratégia de envelopes.
- Permitir informar valores detalhados para a estratégia zero-base, validando automaticamente a soma com a renda.

### Novos observers

- Observer para registrar alertas em arquivo de log.
- Observer para simular envio de e-mails.
- Integração futura com APIs/webhooks.

### Novos decoradores

- Decorador para parcelamento de compras.
- Decorador para aplicação de impostos adicionais em determinadas categorias.
- Decorador para acúmulo de pontos em “programas de fidelidade”.

### Interface de usuário mais rica

- Exposição de uma API REST (por exemplo, com Flask ou FastAPI).
- Interface web para visualização de categorias, metas, lançamentos e alertas.

### Relatórios

- Relatórios mensais por categoria.
- Comparação gráfica entre metas e gastos ao longo do tempo.


## Instalar, testar e rodar a aplicação
**OBS: Caso tiver o Python 3, trocar o comando "python" por "python3"**

### Windows
python -m venv .venv
.venv\Scripts\activate
pip install pytest

### Linux/MAC
python -m venv .venv
source .venv/bin/activate
pip install pytest

- Comando para rodar a aplicação: python -m app.main
- Comando para rodar os testes da aplicação: pytest
