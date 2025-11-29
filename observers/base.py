from abc import ABC, abstractmethod
from typing import Any


class BudgetObserver(ABC):
    @abstractmethod
    def update(self, event: Any) -> None:
        raise NotImplementedError
