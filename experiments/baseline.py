import csv
from protocol.protocol import Protocol
from agents.borrower import Borrower
from agents.liquidator import Liquidator
from oracle.oracle import Oracle
from env.world import World

def run():
    protocol = Protocol()
    borrowers = [Borrower() for _ in range(1000)]
    liquidators = [Liquidator() for _ in range(10)]
    oracle = Oracle()

    world = World(protocol, borrowers, liquidators, oracle)

    with open("run_liquidaor_constrains.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["day", "utilization", "interest_rate", "price", "divergence"])

        for _ in range(365):
            world.step()
            writer.writerow([
                world.day,
                round(protocol.utilization(), 3),
                round(protocol.interest_rate(), 3),
                round(oracle.reported_price, 3),
                round(oracle.divergence(), 3),
            ])

    print("bad debt", protocol.bad_debt)

