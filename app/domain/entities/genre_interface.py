from dataclasses import dataclass


@dataclass
class IGenre:
    """A Genre"""

    id: int
    genre: str