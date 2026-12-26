from app.players.elves.elf import Elf


class Druid(Elf):
    def __init__(self, name: str, skills: dict) -> None:
        super().__init__(name, skills)

    def cast_spell(self) -> None:
        print(f"{self.name} is casting a spell")

    def get_rating(self) -> int:
        return super().get_rating() + 15
