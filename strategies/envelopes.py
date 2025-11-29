from typing import Dict
from domain.budget import Budget
from .base import PlanningStrategy


class EnvelopesStrategy(PlanningStrategy):
    """
    Distribui a renda em percentuais definidos por categoria.

    Exemplo de config:
    {
        "Mercado": 0.25,
        "Aluguel": 0.40,
        "Lazer": 0.10,
        "Transporte": 0.10,
        "Outros": 0.15,
    }
    """

    def __init__(self, percentages: Dict[str, float]) -> None:
        total = sum(percentages.values())
        if not 0.99 <= total <= 1.01:
            raise ValueError("A soma dos percentuais deve ser aproximadamente 1.0")
        self.percentages = percentages

    def plan(self, budget: Budget) -> None:
        for name, pct in self.percentages.items():
            budget.set_category_goal(name, budget.income * pct)
