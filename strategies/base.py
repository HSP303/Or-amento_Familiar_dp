from abc import ABC, abstractmethod
from domain.budget import Budget


class PlanningStrategy(ABC):
    @abstractmethod
    def plan(self, budget: Budget) -> None:
        """Define metas de categorias com base na renda e/ou configuração."""
        raise NotImplementedError


class BudgetPlanner:
    """
    Context do Strategy: usa uma PlanningStrategy para distribuir a renda
    entre as categorias.
    """

    def __init__(self, budget: Budget, strategy: PlanningStrategy) -> None:
        self.budget = budget
        self._strategy = strategy

    def set_strategy(self, strategy: PlanningStrategy) -> None:
        self._strategy = strategy

    def apply_planning(self) -> None:
        self._strategy.plan(self.budget)
