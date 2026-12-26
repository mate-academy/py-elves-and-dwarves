from abc import ABC, abstractmethod


class Player(ABC):
    def __init__(self, name: str, level: int, health: int) -> None:
        self.name = name
        self.level = level
        self.health = health

    @abstractmethod
    def attack(self) -> None:
        pass

    def heal(self) -> None:
        print(f"{self.name} heals")
