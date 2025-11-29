from dataclasses import dataclass
from typing import Any, Dict, List

from .base import BudgetObserver


@dataclass
class BudgetEvent:
    type: str
    payload: Dict[str, Any]


class BudgetNotifier:
    """
    Subject do Observer: mantém lista de observers e dispara eventos.
    """

    def __init__(self) -> None:
        self._observers: List[BudgetObserver] = []

    def subscribe(self, observer: BudgetObserver) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def unsubscribe(self, observer: BudgetObserver) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, event: BudgetEvent) -> None:
        for observer in list(self._observers):
            observer.update(event)
