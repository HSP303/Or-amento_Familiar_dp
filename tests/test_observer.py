from domain.budget import Budget, Transaction
from observers.notifier import BudgetNotifier, BudgetEvent
from observers.base import BudgetObserver


class FakeObserver(BudgetObserver):
    def __init__(self) -> None:
        self.received = []

    def update(self, event: BudgetEvent) -> None:
        self.received.append(event)


def test_observer_notified_when_category_exceeds_goal():
    notifier = BudgetNotifier()
    observer = FakeObserver()
    notifier.subscribe(observer)

    budget = Budget(income=1000.0, notifier=notifier)
    budget.set_category_goal("Lazer", 100.0)

    tx = Transaction(category="Lazer", description="Cinema", amount=150.0)
    budget.add_transaction(tx)

    assert len(observer.received) == 1
    event = observer.received[0]
    assert event.type == "CATEGORY_GOAL_EXCEEDED"
    assert event.payload["category"].name == "Lazer"
