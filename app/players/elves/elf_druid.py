from app.players.elves.elf import Elf


class ElfDruid(Elf):
    def attack(self) -> None:
        print(f"{self.name} attacks with magic")

    def heal(self) -> None:
        print(f"{self.name} heals with nature")
