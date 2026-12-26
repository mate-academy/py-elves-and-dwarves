from app.players.dwarves.dwarf import Dwarf


class DwarfBlacksmith(Dwarf):
    def attack(self) -> None:
        print(f"{self.name} attacks with a hammer")
