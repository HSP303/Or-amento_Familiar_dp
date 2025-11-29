from dataclasses import dataclass
from typing import Dict, Optional

from observers.notifier import BudgetNotifier, BudgetEvent


@dataclass
class Category:
    name: str
    goal: float = 0.0
    spent: float = 0.0

    def __repr__(self) -> str:
        return f"Category(name={self.name!r}, goal={self.goal}, spent={self.spent})"


@dataclass
class Transaction:
    category: str
    description: str
    amount: float  # valor positivo = gasto


class Budget:
    """
    Representa o orçamento familiar:
    - renda mensal
    - categorias com metas
    - lançamentos (gastos)
    - integração com Observer para alertas
    """

    def __init__(self, income: float, notifier: Optional[BudgetNotifier] = None) -> None:
        self.income = income
        self.categories: Dict[str, Category] = {}
        self.notifier = notifier

    def set_category_goal(self, name: str, goal: float) -> None:
        if name in self.categories:
            self.categories[name].goal = goal
        else:
            self.categories[name] = Category(name=name, goal=goal)

    def get_category(self, name: str) -> Category:
        if name not in self.categories:
            self.categories[name] = Category(name=name)
        return self.categories[name]

    def add_transaction(self, transaction: Transaction) -> None:
        category = self.get_category(transaction.category)
        category.spent += transaction.amount

        if self.notifier and category.spent > category.goal > 0:
            event = BudgetEvent(
                type="CATEGORY_GOAL_EXCEEDED",
                payload={"category": category, "transaction": transaction},
            )
            self.notifier.notify(event)

    def summary(self) -> str:
        lines = [f"Renda mensal: R$ {self.income:.2f}", "Categorias:"]
        for cat in self.categories.values():
            lines.append(
                f"- {cat.name}: meta R$ {cat.goal:.2f}, gasto R$ {cat.spent:.2f}"
            )
        return "\n".join(lines)
