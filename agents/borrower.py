import random

class Borrower:
    def __init__(self):
        self.principal = 0.0
        self.age = 0
        self.health = 2.0
        self.tolerance = random.uniform(0.10, 0.45)
        self.borrow_step = random.uniform(500, 1000)
        self.collateral = random.uniform(2_000, 10_000)
    def decide(self, obs):
        """
        obs = {
            "rate": float,
            "utilization": float.
            "health_risk": float,
        }
        """
        action = {"borrow": 0.0, "repay": 0.0}

        # Borrow decision
        if obs["rate"] < self.tolerance:
            action["borrow"] = self.borrow_step

        # Repay decision (temporary naive rule)
        if self.principal > 0:
            interest_cost = obs["rate"] * self.principal
            health_risk = obs["health_risk"] * self.principal
            if health_risk > interest_cost:
                action["repay"] = self.principal * 0.3
        return action