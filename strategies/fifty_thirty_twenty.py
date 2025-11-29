from domain.budget import Budget
from .base import PlanningStrategy


class FiftyThirtyTwentyStrategy(PlanningStrategy):
    """
    50% Essenciais, 30% Desejos, 20% Poupança.

    Espera categorias chamadas:
    - 'Essenciais'
    - 'Desejos'
    - 'Poupança'
    """

    def plan(self, budget: Budget) -> None:
        needs = budget.income * 0.50
        wants = budget.income * 0.30
        savings = budget.income * 0.20

        budget.set_category_goal("Essenciais", needs)
        budget.set_category_goal("Desejos", wants)
        budget.set_category_goal("Poupança", savings)
