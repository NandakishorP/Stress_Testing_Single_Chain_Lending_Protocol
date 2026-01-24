import random

class Borrower:
    def __init__(self):
        self.principal = 0.0
        self.age = 0
        self.health = 2.0
        self.tolerance = random.uniform(0.10, 0.45)
        self.borrow_step = random.uniform(500, 1000)
        self.collateral = random.uniform(2_000, 10_000)
        self.risk_appetite = random.uniform(0,1)
        self.target_health = 1.0 + random.uniform(0.05, 0.4)
    def decide(self, obs):
        """
        obs = {
            "rate": float,
            "utilization": float.
            "health": float,
            "liquidation_penalty": float,
        }
        """
        action = {"borrow": 0.0, "repay": 0.0}

        if obs["rate"] < self.tolerance:
            action["borrow"] = self.borrow_step

        if self.principal > 0:
            health = obs["health"]
            rate = obs["rate"]

            interest_cost = rate * self.principal      
            penalty = obs["liquidation_penalty"]                             
            liquidation_penalty_user = penalty * self.principal
            expected_liquidation_cost = max(0, 1.0 - health) * liquidation_penalty_user

            if health < self.target_health:
                if expected_liquidation_cost > interest_cost * (1 + self.risk_appetite):
                    action["repay"] = self.principal * 0.15
                else:
                    action["repay"] = 0.0
        return action