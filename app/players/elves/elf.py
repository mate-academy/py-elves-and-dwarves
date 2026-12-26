from app.players.player import Player


class Elf(Player):
    def __init__(self, name: str, skills: dict) -> None:
        super().__init__(name, skills)

    def get_rating(self) -> int:
        return sum(self.skills.values())

    def sing(self) -> None:
        print(f"{self.name} is singing")
