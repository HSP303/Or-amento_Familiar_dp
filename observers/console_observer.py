from .base import BudgetObserver
from .notifier import BudgetEvent


class ConsoleAlertObserver(BudgetObserver):
    """
    Observer concreto que escreve o alerta no console.
    """

    def update(self, event: BudgetEvent) -> None:
        if event.type == "CATEGORY_GOAL_EXCEEDED":
            category = event.payload["category"]
            print(
                f"[ALERTA] Categoria '{category.name}' excedeu a meta! "
                f"Gasto: R$ {category.spent:.2f} / Meta: R$ {category.goal:.2f}"
            )
