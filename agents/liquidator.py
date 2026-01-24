import random

class Liquidator:
    def __init__(
        self,
        capital=500_000,
        max_liquidations_per_day=10,
        min_profit_threshold=0.02,
    ):
        self.initial_capital = capital
        self.capital = capital
        self.max_liquidations_per_day = max_liquidations_per_day
        self.min_profit_threshold = min_profit_threshold
        self.liquidations_today = 0

    def reset_day(self):
        self.liquidations_today = 0

    def can_liquidate(self, borrower, obs):
        if self.liquidations_today >= self.max_liquidations_per_day:
            return False

        if self.capital <= 0:
            return False

        if borrower.health >= 1.0:
            return False

        penalty = obs["liquidation_penalty"]

        # Expected profit approximation
        expected_profit_ratio = penalty * (1.0 - borrower.health)

        return expected_profit_ratio >= self.min_profit_threshold

    def liquidate(self, borrower, protocol):
        max_repay = borrower.principal * 0.5
        repay_amount = min(max_repay, self.capital)

        if repay_amount <= 0:
            return 0

        seized = repay_amount * (1 + protocol.liquidation_penalty)

        # Apply liquidation
        borrower.principal -= repay_amount
        self.capital -= repay_amount
        self.liquidations_today += 1

        protocol.total_borrowed -= repay_amount
        protocol.liquidation_volume += repay_amount

        return repay_amount