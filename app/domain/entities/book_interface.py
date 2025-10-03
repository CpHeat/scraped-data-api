from dataclasses import dataclass
from datetime import datetime


@dataclass
class IBook:
    """A Book"""

    id: int
    title: str
    type: str
    thumbnail: str
    link: str
    description: str
    genre: str
    rating: int
    price: float
    availability: bool
    stock: int
    upc: str
    tax: int
    reviews: int
    scraped_at: datetime

@dataclass
class IBookSummary:
    """Summary of a book"""
    id: int
    title: str
    type: str
    link: str
    genre: str
    price: float
    rating: int

@dataclass
class IBookRecommendation:
    """Recomendation for a book"""
    id: int
    title: str
    type: str
    link: str
    genre: str
    price: float
    rating: int
    description: str

@dataclass
class IBookUpdateSummary:
    id: int
    title: str
    type: str
    link: str
    genre: str

@dataclass
class IBookUpdate:
    price: float
    rating: int
    scraped_at: datetime