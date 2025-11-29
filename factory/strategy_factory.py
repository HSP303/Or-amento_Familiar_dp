from typing import Dict

from strategies.base import PlanningStrategy
from strategies.fifty_thirty_twenty import FiftyThirtyTwentyStrategy
from strategies.envelopes import EnvelopesStrategy
from strategies.zero_based import ZeroBasedStrategy


def create_planning_strategy(
    kind: str,
    income: float,
) -> PlanningStrategy:
    """
    Factory simples para criar a strategy com base em uma string.
    """

    if kind == "50-30-20":
        return FiftyThirtyTwentyStrategy()

    if kind == "envelopes":
        # Exemplo fixo (poderia vir de config/entrada de usuário)
        config: Dict[str, float] = {
            "Mercado": 0.25,
            "Aluguel": 0.40,
            "Lazer": 0.10,
            "Transporte": 0.10,
            "Outros": 0.15,
        }
        return EnvelopesStrategy(config)

    if kind == "zero-base":
        # Exemplo simples, soma deve bater com renda
        allocations = {
            "Essenciais": income * 0.60,
            "Desejos": income * 0.20,
            "Poupança": income * 0.20,
        }
        return ZeroBasedStrategy(allocations)

    raise ValueError(f"Tipo de estratégia desconhecido: {kind}")
