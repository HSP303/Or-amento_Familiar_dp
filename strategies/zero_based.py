from typing import Dict
from domain.budget import Budget
from .base import PlanningStrategy


class ZeroBasedStrategy(PlanningStrategy):
    """
    Distribuição zero-based: o usuário passa valores exatos por categoria,
    e a soma deve bater com a renda.
    """

    def __init__(self, allocations: Dict[str, float]) -> None:
        self.allocations = allocations

    def plan(self, budget: Budget) -> None:
        total = sum(self.allocations.values())
        if round(total, 2) != round(budget.income, 2):
            raise ValueError(
                f"Soma das alocações ({total}) diferente da renda ({budget.income})"
            )
        for name, value in self.allocations.items():
            budget.set_category_goal(name, value)
