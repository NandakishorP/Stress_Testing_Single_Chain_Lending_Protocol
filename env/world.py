class World:
    def __init__(self, protocol, borrowers, liquidators, oracle):
        self.protocol = protocol
        self.borrowers = borrowers
        self.liquidators = liquidators
        self.oracle = oracle
        self.day = 0

    def step(self):
        self.oracle.step()

        price = self.oracle.reported_price
        rate = self.protocol.interest_rate()
        util = self.protocol.utilization()
        divergence = self.oracle.divergence()

        if divergence > 0.2:
            effective_ltv = 0.5
        elif divergence > 0.1:
            effective_ltv = 0.6
        else:
            effective_ltv = 0.75

        for b in self.borrowers:
            obs = {
                "rate": rate,
                "utilization": util,
                "health": b.health,
                "liquidation_penalty": self.protocol.liquidation_penalty,
                "oracle_divergence": divergence,
            }

            action = b.decide(obs)

            # ---- Borrow ----
            borrow = action["borrow"]
            max_borrow = b.collateral * price * effective_ltv

            if borrow > 0:
                if (
                    self.protocol.total_borrowed + borrow <= self.protocol.total_supply
                    and b.principal + borrow <= self.protocol.max_borrow_per_user
                    and b.principal + borrow <= max_borrow
                ):
                    b.principal += borrow
                    self.protocol.total_borrowed += borrow

            # ---- Repay ----
            min_repay = self.protocol.min_repay_rate * b.principal * b.age
            min_repay = min(min_repay, b.principal * 0.2)

            repay = max(action["repay"], min_repay)
            repay = min(repay, b.principal)

            if repay > 0:
                b.principal -= repay
                self.protocol.total_borrowed -= repay
                b.age = 0

            # ---- Update health ----
            if b.principal > 0:
                b.health = (b.collateral * price) / b.principal
            else:
                b.health = float("inf")

            # ---- Liquidation ----
            if b.health < 1.0:
                for l in self.liquidators:
                    if l.decide(b):
                        close_factor = 0.5
                        repayable = b.principal * close_factor
                        seized = repayable * self.protocol.liquidation_penalty
                        seized = min(seized, b.principal)

                        b.principal -= seized
                        self.protocol.total_borrowed -= seized
                        break

            if b.principal > 0:
                b.age += 1

        self.day += 1