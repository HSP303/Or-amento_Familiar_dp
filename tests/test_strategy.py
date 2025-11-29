from domain.budget import Budget
from strategies.base import BudgetPlanner
from strategies.fifty_thirty_twenty import FiftyThirtyTwentyStrategy
from strategies.zero_based import ZeroBasedStrategy


def test_strategy_switch_changes_goals():
    budget = Budget(income=1000.0)
    planner = BudgetPlanner(budget, FiftyThirtyTwentyStrategy())
    planner.apply_planning()

    goals_50_30_20 = {
        name: cat.goal for name, cat in budget.categories.items()
    }

    zero_alloc = {
        "Essenciais": 600.0,
        "Desejos": 200.0,
        "Poupança": 200.0,
    }
    planner.set_strategy(ZeroBasedStrategy(zero_alloc))
    planner.apply_planning()

    goals_zero = {
        name: cat.goal for name, cat in budget.categories.items()
    }

    assert goals_50_30_20 != goals_zero
