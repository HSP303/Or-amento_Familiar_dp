from domain.budget import Transaction
from .base import TransactionProcessorDecorator


class CashbackDecorator(TransactionProcessorDecorator):
    """
    Aplica cashback em percentual, reduzindo o valor efetivo do gasto.
    Ex.: 10% de cashback em uma compra de 100 => gasto efetivo 90.
    """

    def __init__(self, wrapped, cashback_percent: float) -> None:
        super().__init__(wrapped)
        self.cashback_percent = cashback_percent

    def process(self, transaction: Transaction) -> Transaction:
        base_tx = self._wrapped.process(transaction)
        factor = 1 - (self.cashback_percent / 100.0)
        new_amount = base_tx.amount * factor
        return Transaction(
            category=base_tx.category,
            description=f"{base_tx.description} (cashback {self.cashback_percent:.1f}%)",
            amount=new_amount,
        )
