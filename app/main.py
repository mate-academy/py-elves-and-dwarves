from app.players.dwarves.dwarf_blacksmith import DwarfBlacksmith
from app.players.dwarves.dwarf_warrior import DwarfWarrior
from app.players.elves.elf_druid import ElfDruid
from app.players.elves.elf_ranger import ElfRanger


def create_players() -> list:
    return [
        ElfRanger("Legolas", 10, 100),
        ElfDruid("Malfurion", 10, 100),
        DwarfWarrior("Gimli", 10, 100),
        DwarfBlacksmith("Brann", 10, 100),
    ]


def attack_all(players: list) -> None:
    for player in players:
        player.attack()


def heal_all(players: list) -> None:
    for player in players:
        player.heal()
