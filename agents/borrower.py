import random

class Borrower:
    def __init__(self):
        self.principal = 0.0
        self.age = 0
        self.health = float("inf")

        self.tolerance = random.uniform(0.10, 0.45)
        self.borrow_step = random.uniform(500, 1000)
        self.collateral = random.uniform(2_000, 10_000)

        self.risk_appetite = random.uniform(0, 1)
        self.target_health = 1.0 + random.uniform(0.05, 0.4)

    def decide(self, obs):
        action = {"borrow": 0.0, "repay": 0.0}

        divergence = obs["oracle_divergence"]

        # Borrowing freezes during oracle instability
        if obs["rate"] < self.tolerance and divergence < 0.15:
            action["borrow"] = self.borrow_step

        if self.principal > 0:
            health = obs["health"]
            rate = obs["rate"]

            interest_cost = rate * self.principal
            liquidation_cost = (1 - health) * obs["liquidation_penalty"] * self.principal
            liquidation_cost = max(liquidation_cost, 0)

            if health < self.target_health:
                if liquidation_cost > interest_cost * (1 + self.risk_appetite):
                    action["repay"] = self.principal * 0.15

        return action