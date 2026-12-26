from app.players.dwarves.dwarf import Dwarf


class DwarfWarrior(Dwarf):
    def attack(self) -> None:
        print(f"{self.name} attacks with an axe")
