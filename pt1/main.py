from icebreaker import Icebreaker
from runner import Runner
import random

if __name__ == "__main__":
    ice1 = Icebreaker("BlackIce Fracter", 6, 12, "fracter")
    ice2 = Icebreaker("Pipeline Decoder", 8, 13, "decoder")

    r1 = Runner("Mario", 50, random.randint(1, 20), random.randint(1, 20), ice1)
    r2 = Runner("Luca", 50, random.randint(1, 20), random.randint(1, 20), ice2)

    for i in range(3):
        print(f"Turn {i + 1} {'-' * 16}")
        damage = 0
        if i % 2 == 0:
            damage = r1.attack(r2)
            print(f"r1 to r2 damage: {damage}")
            print(r2)
        else:
            damage = r2.attack(r1)
            print(f"r2 to r1 damage: {damage}")
            print(r1)

    print('-' * 16) 
    if r1.integrity > r2.integrity:
        print(f"{r1.handle} won with {r1.integrity} PV")
    else:
        print(f"{r2.handle} won with {r2.integrity} PV")
