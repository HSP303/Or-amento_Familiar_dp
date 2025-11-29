from domain.budget import Transaction
from decorators.base import SimpleTransactionProcessor
from decorators.cashback import CashbackDecorator
from decorators.discount import PercentageDiscountDecorator


def test_cashback_and_discount_composition():
    tx = Transaction(category="Mercado", description="Compra", amount=100.0)

    processor = SimpleTransactionProcessor()
    processor = PercentageDiscountDecorator(processor, 10.0)  # 100 -> 90
    processor = CashbackDecorator(processor, 5.0)             # 90 -> 85.5

    result = processor.process(tx)
    assert result.amount == 90.0 * 0.95
    assert "desconto" in result.description
    assert "cashback" in result.description
