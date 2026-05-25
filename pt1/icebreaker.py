import random

class Icebreaker:
    def __init__(self, name: str, min_damage: int, max_damage: int, itype: str):
        self.name = name
        self.min_damage = min_damage
        self.max_damage = max_damage

        if self.min_damage < 1:
            self.min_damage = 1

        if self.max_damage < self.min_damage:
            self.max_damage = self.min_damage

        if itype == "fracter" or itype == "decoder":
            self.type = itype
        else:
            self.type = "fracter"


    def get_damage(self) -> int:
        values = range(self.min_damage, self.max_damage + 1)
        return random.sample(values, 1)[0]

    def __str__(self) -> str:
        d = 16
        return (
            f"{'-' * d}\n"
            f"name: {self.name}\n"
            f"type: {self.type}\n"
            f"damage: {self.min_damage}-{self.max_damage}\n"
            f"{'-' * d}"
        )
