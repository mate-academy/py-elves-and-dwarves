from app.players.dwarves.dwarf import Dwarf


class DwarfBlacksmith(Dwarf):
    def __init__(self, name: str, skills: dict) -> None:
        super().__init__(name, skills)

    def forge_weapon(self) -> None:
        print(f"{self.name} is forging a weapon")

    def get_rating(self) -> int:
        return super().get_rating() + 15
