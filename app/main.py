from infra.config import AppConfig
from domain.budget import Budget, Transaction
from observers.notifier import BudgetNotifier
from observers.console_observer import ConsoleAlertObserver
from strategies.base import BudgetPlanner
from factory.strategy_factory import create_planning_strategy
from decorators.base import SimpleTransactionProcessor
from decorators.cashback import CashbackDecorator
from decorators.discount import PercentageDiscountDecorator


def _print_footer() -> None:
    print()
    print(f"Desenvolvido por: {AppConfig.AUTHOR}")
    print("-" * 50)


def main() -> None:
    print("=" * 50)
    print(f"{AppConfig.APP_NAME}")
    print("=" * 50)

    income = float(input("Informe sua renda mensal (R$): "))
    notifier = BudgetNotifier()
    notifier.subscribe(ConsoleAlertObserver())
    budget = Budget(income=income, notifier=notifier)

    # strategy padrão
    planner = BudgetPlanner(
        budget=budget,
        strategy=create_planning_strategy("50-30-20", income=income),
    )

    while True:
        print("\nMenu:")
        print("1 - Definir/alterar estratégia de planejamento")
        print("2 - Aplicar planejamento às categorias")
        print("3 - Definir/alterar meta de categoria manualmente")
        print("4 - Registrar lançamento")
        print("5 - Ver resumo do orçamento")
        print("0 - Sair")

        option = input("Opção: ").strip()

        if option == "1":
            print("Escolha a estratégia:")
            print("a) 50-30-20")
            print("b) Envelopes")
            print("c) Zero-base")
            opt = input("Estratégia: ").strip().lower()
            kind_map = {"a": "50-30-20", "b": "envelopes", "c": "zero-base"}
            kind = kind_map.get(opt)
            if not kind:
                print("Opção inválida.")
            else:
                planner.set_strategy(create_planning_strategy(kind, income))
                print(f"Estratégia alterada para: {kind}")

        elif option == "2":
            try:
                planner.apply_planning()
                print("Planejamento aplicado às categorias.")
            except Exception as e:
                print(f"Erro ao aplicar planejamento: {e}")

        elif option == "3":
            name = input("Nome da categoria: ")
            goal = float(input("Meta (R$): "))
            budget.set_category_goal(name, goal)
            print("Meta atualizada.")

        elif option == "4":
            category = input("Categoria: ")
            description = input("Descrição: ")
            amount = float(input("Valor (R$): "))

            processor = SimpleTransactionProcessor()

            use_discount = input("Aplicar desconto percentual? (s/n) ").strip().lower()
            if use_discount == "s":
                pct = float(input("Percentual de desconto (%): "))
                processor = PercentageDiscountDecorator(processor, pct)

            use_cashback = input("Aplicar cashback? (s/n) ").strip().lower()
            if use_cashback == "s":
                pct = float(input("Percentual de cashback (%): "))
                processor = CashbackDecorator(processor, pct)

            tx = Transaction(category=category, description=description, amount=amount)
            tx_processed = processor.process(tx)
            budget.add_transaction(tx_processed)
            print(
                f"Lançamento registrado. Valor efetivo: R$ {tx_processed.amount:.2f}"
            )

        elif option == "5":
            print()
            print(budget.summary())

        elif option == "0":
            print("Saindo...")
            _print_footer()
            break

        else:
            print("Opção inválida.")

        _print_footer()


if __name__ == "__main__":
    main()
