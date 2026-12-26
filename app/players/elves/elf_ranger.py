from app.players.elves.elf import Elf


class ElfRanger(Elf):
    def attack(self) -> None:
        print(f"{self.name} attacks with a bow")
