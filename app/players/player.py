from abc import ABC, abstractmethod


class Player(ABC):
    def __init__(self, name: str, skills: dict) -> None:
        self.name = name
        self.skills = skills

    @abstractmethod
    def get_rating(self) -> int:
        pass
