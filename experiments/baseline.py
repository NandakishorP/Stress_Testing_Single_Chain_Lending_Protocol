from protocol.protocol import Protocol
from agents.borrower import Borrower
from env.world import World

def run():
    protocol = Protocol()
    borrowers = [Borrower() for _ in range(1000)]
    world = World(protocol, borrowers)

    for _ in range(365):
        world.step()
        print(
            world.day,
            round(protocol.utilization(), 3),
            round(protocol.interest_rate(), 3),
        )