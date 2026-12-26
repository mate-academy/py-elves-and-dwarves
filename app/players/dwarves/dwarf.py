from app.players.player import Player


class Dwarf(Player):
    def __init__(self, name: str, skills: dict) -> None:
        super().__init__(name, skills)

    def get_rating(self) -> int:
        return len(self.skills) * 10

    def drink_beer(self) -> None:
        print(f"{self.name} is drinking beer")
