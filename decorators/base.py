from abc import ABC, abstractmethod
from domain.budget import Transaction


class TransactionProcessor(ABC):
    @abstractmethod
    def process(self, transaction: Transaction) -> Transaction:
        raise NotImplementedError


class SimpleTransactionProcessor(TransactionProcessor):
    """
    Componente concreto que apenas devolve a transação sem alteração.
    """

    def process(self, transaction: Transaction) -> Transaction:
        return transaction


class TransactionProcessorDecorator(TransactionProcessor):
    """
    Decorator base: mantém a mesma interface de TransactionProcessor
    e recebe um 'wrapped'.
    """

    def __init__(self, wrapped: TransactionProcessor) -> None:
        self._wrapped = wrapped
