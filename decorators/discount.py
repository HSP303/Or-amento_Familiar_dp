from domain.budget import Transaction
from .base import TransactionProcessorDecorator


class PercentageDiscountDecorator(TransactionProcessorDecorator):
    """
    Desconto em percentual sobre o valor do lançamento.
    Ex.: 20% de desconto em 200 => 160.
    """

    def __init__(self, wrapped, discount_percent: float) -> None:
        super().__init__(wrapped)
        self.discount_percent = discount_percent

    def process(self, transaction: Transaction) -> Transaction:
        base_tx = self._wrapped.process(transaction)
        factor = 1 - (self.discount_percent / 100.0)
        new_amount = base_tx.amount * factor
        return Transaction(
            category=base_tx.category,
            description=f"{base_tx.description} (desconto {self.discount_percent:.1f}%)",
            amount=new_amount,
        )
