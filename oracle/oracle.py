import random

class Oracle:
    def __init__(self, initial_price=1.0):
        self.true_price = initial_price
        self.reported_price = initial_price

        self.volatility = 0.02
        self.shock_prob = 0.02
        self.shock_size = 0.25
        self.smoothing = 0.9
        self.lag_prob = 0.05

    def step(self):
        drift = random.gauss(0, self.volatility)
        self.true_price *= (1 + drift)

        if random.random() < self.shock_prob:
            shock = random.choice([-1, 1]) * self.shock_size
            self.true_price *= (1 + shock)

        if random.random() > self.lag_prob:
            self.reported_price = (
                self.smoothing * self.reported_price
                + (1 - self.smoothing) * self.true_price
            )

    def divergence(self):
        return abs(self.true_price - self.reported_price) / self.true_price