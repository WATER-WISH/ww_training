class Enemy:
    pop_count: int = 0
    def __init__(self, _name: str, _ap: int, _hp: int):
        self.name: str = _name
        self.hp: int = _hp
        self.attack_power: int = _ap

    def display_my_status(self):
        print(self.name)
        print(self.hp)
        print(self.attack_power)


class Player:
    kill_count: int = 7

    def __init__(self, _name: str, _ap: int, _hp: int):
        self.name: str = _name
        self.hp: int = _hp
        self.attack_power: int = _ap

    def attacked(self,enemy: Enemy):
        enemy.hp -= self.attack_power

    def was_attacked(self, _ap:int):
        self.hp -= _ap

        pass

    def enhancement(self):
        self._growth_hp()
        self._growth_ap()

    def _growth_hp(self):
        self.hp += 10

    def _growth_ap(self):
        self.attack_power += 1

    @classmethod
    def display_kill_count(cls):
        print(cls.kill_count)

class Weapon:
    def __init__(self,_name: str ,_ap: int,_growth_rate: int):
        self.name: str = _name
        self.attack_power: float = _ap
        self.growth_rate: int = _growth_rate

    def __del__(self):
        print("こわれた！")

    def enhancement(self):
        self.attack_power += self.growth_rate

if __name__ == "__main__":
    enemy_1 = Enemy(_name="すらいむ",_ap=1,_hp=100)
    player_1 = Player(_name="はしぐち",_ap=5,_hp=100)

    player_1.attacked(enemy_1)
    print(enemy_1.hp)


