import random

class Borrower:
    def __init__(self):
        self.principal = 0.0
        self.age = 0

        self.tolerance = random.uniform(0.10, 0.45)
        self.borrow_step = random.uniform(500, 1000)

    def decide(self, obs):
        """
        obs = {
            "rate": float,
            "utilization": float.
            "liquidation_risk": float,
        }
        """
        action = {"borrow": 0.0, "repay": 0.0}

        # Borrow decision
        if obs["rate"] < self.tolerance:
            action["borrow"] = self.borrow_step

        # Repay decision (temporary naive rule)
        if self.principal > 0:
            interest_cost = obs["rate"] * self.principal
            liquidation_risk = obs.get("liquidation_risk", 0.0)

            if liquidation_risk > interest_cost:
                action["repay"] = self.principal * 0.25

        return action