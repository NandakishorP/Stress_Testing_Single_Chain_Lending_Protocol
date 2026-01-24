class World:
    def __init__(self, protocol, borrowers,liquidators):
        self.protocol = protocol
        self.borrowers = borrowers
        self.day = 0
        self.liquidators =  liquidators 
    def step(self):
        rate = self.protocol.interest_rate()
        util = self.protocol.utilization()
        for b in self.borrowers:
            obs = {
                "rate": rate,
                "utilization": util,
                "health": b.health,
                "liquidation_penalty": self.protocol.liquidation_penalty,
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
                b.health = b.collateral / b.principal
                b.age += 1
            else:
                b.health = float('inf')

            for l in self.liquidators:
                if l.decide(b, obs):
                    penalty = self.protocol.liquidation_penalty
                    seized = b.principal * penalty
                    b.principal -= seized
                    self.protocol.total_borrowed -= seized
        self.day += 1