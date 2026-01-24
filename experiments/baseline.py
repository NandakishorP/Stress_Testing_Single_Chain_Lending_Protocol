import csv
from protocol.protocol import Protocol
from agents.borrower import Borrower
from agents.liquidator import Liquidator
from env.world import World

def run():
    protocol = Protocol()
    borrowers = [Borrower() for _ in range(1000)]
    liquidator = [Liquidator() for _ in range(10)]
    world = World(protocol, borrowers, liquidator)

    with open("run_baseline_v1_liq_penality_70.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["day", "utilization", "interest_rate"])

        for _ in range(365):
            world.step()
            writer.writerow([
                world.day,
                round(protocol.utilization(), 3),
                round(protocol.interest_rate(), 3),
            ])