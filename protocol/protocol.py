class Protocol:
    def __init__(self):
        self.total_supply = 10_000_000
        self.total_borrowed = 0.0

        self.kink = 0.8
        self.base_rate = 0.02
        self.max_rate = 0.20

        self.max_borrow_per_user = 50_000
        self.liquidation_penalty = 0.30
        self.min_repay_rate = 0.002
        self.bad_debt = 0.0
        self.liquidation_volume = 0.0

    def utilization(self):
        return self.total_borrowed / self.total_supply

    def interest_rate(self):
        util = self.utilization()
        if util < self.kink:
            return self.base_rate + (self.max_rate - self.base_rate) * (util / self.kink)
        return self.max_rate + self.max_rate * ((util - self.kink) / (1 - self.kink))