from app.players.elves.elf import Elf


class ElfRanger(Elf):
    def __init__(self, name: str, skills: dict) -> None:
        super().__init__(name, skills)

    def shoot_bow(self) -> None:
        print(f"{self.name} is shooting an arrow")

    def get_rating(self) -> int:
        return super().get_rating() + 10
