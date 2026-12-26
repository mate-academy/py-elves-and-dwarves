from app.players.player import Player


class Dwarf(Player):
    def attack(self) -> None:
        print(f"{self.name} attacks")
