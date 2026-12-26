from app.players.player import Player


class Elf(Player):
    def attack(self) -> None:
        print(f"{self.name} attacks")

    def heal(self) -> None:
        print(f"{self.name} heals with magic")
