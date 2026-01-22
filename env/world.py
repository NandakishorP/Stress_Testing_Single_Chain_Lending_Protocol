class World:
    def __init__(self, protocol, borrowers):
        self.protocol = protocol
        self.borrowers = borrowers
        self.day = 0

    def step(self):
        rate = self.protocol.interest_rate()
        util = self.protocol.utilization()
        liquidation_risk = 0.0
        if util > 0.85:
            liquidation_risk = (util - 0.85) * 5
        for b in self.borrowers:
            obs = {
                "rate": rate,
                "utilization": util,
                "liquidation_risk": liquidation_risk,
            }

            action = b.decide(obs)

            # ---- Borrow ----
            borrow = action["borrow"]
            if borrow > 0:
                if (
                    self.protocol.total_borrowed + borrow <= self.protocol.total_supply
                    and b.principal + borrow <= self.protocol.max_borrow_per_user
                ):
                    b.principal += borrow
                    self.protocol.total_borrowed += borrow

            # ---- Repay ----
            repay = min(action["repay"], b.principal)
            if repay > 0:
                b.principal -= repay
                self.protocol.total_borrowed -= repay
                b.age = 0

            if b.principal > 0:
                b.age += 1

        self.day += 1