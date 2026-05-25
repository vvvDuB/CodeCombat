from icebreaker import Icebreaker

class Runner:
    def __init__(
        self,
        handle: str,
        max_integrity: int,
        power: int,
        finesse: int,
        icebreaker: Icebreaker | None = None,
    ):
        self.handle = handle
        self.max_integrity = max_integrity
        self.integrity = self.max_integrity
        self.power = power
        self.finesse = finesse
        self.icebreaker = icebreaker
    
    def equip(self, icebreaker: Icebreaker) -> None:
        self.icebreaker = icebreaker

    def modifier(self, value: int) -> int:
        return (value - 10) // 2
    
    def is_alive(self) -> bool:
        return self.integrity > 0

    def take_damage(self, amount: int) -> int:
        if amount <= 0:
            return 0

        applied = amount
        if applied > self.integrity:
            applied = self.integrity

        self.integrity -= applied
        return applied
            
    def attack(self, enemy: "Runner") -> int:
        damage = 1
        if self.icebreaker is not None:
            damage = self.icebreaker.get_damage()
            if self.icebreaker.type == "fracter":
                damage += self.modifier(self.power)
            else:
                damage += self.modifier(self.finesse)
                
        if damage < 0:
            damage = 0

        enemy.take_damage(damage)
        return damage

    def __str__(self) -> str:
        return f"handle: {self.handle}\nintegrity: {self.integrity}/{self.max_integrity}"
