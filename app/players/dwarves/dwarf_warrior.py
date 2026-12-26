from app.players.dwarves.dwarf import Dwarf


class DwarfWarrior(Dwarf):
    def __init__(self, name: str, skills: dict) -> None:
        super().__init__(name, skills)

    def attack_with_axe(self) -> None:
        print(f"{self.name} is attacking with an axe")

    def get_rating(self) -> int:
        return super().get_rating() + 20
