class Liquidator:
    def __init__(self):
        self.min_profit = 0.05

    def decide(self, borrower):
        if borrower.health < 1.0:
            expected_profit = (1.1 - borrower.health)
            return expected_profit > self.min_profit
        return False