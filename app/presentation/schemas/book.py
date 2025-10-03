from datetime import datetime
from typing import List

from pydantic import Field, BaseModel, ConfigDict

class BookDetailsResponse(BaseModel):
    """ Schema for a detailed book response """
    id: int = Field(..., title="Book unique identifier")
    title: str = Field(..., title="Book title")
    type: str = Field(..., title="Book type")
    thumbnail: str = Field(..., title="Book thumbnail")
    link: str = Field(..., title="Book link")
    description: str = Field(..., title="Book description")
    genre: str = Field(..., title="Book genre")
    rating: int = Field(..., title="Book rating")
    price: float = Field(..., title="Book price")
    availability: bool = Field(..., title="Book availability")
    stock: int = Field(..., title="Book stock")
    upc: str = Field(..., title="Book upc")
    tax: int = Field(..., title="Book tax")
    reviews: int = Field(..., title="Book reviews")
    scraped_at: datetime = Field(..., title="Book scraped date")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": 992,
                "title": "1,000 Places to See Before You Die",
                "type": "Books",
                "thumbnail": "https://books.toscrape.com/media/cache/9e/10/9e106f81f65b293e488718a4f54a6a3f.jpg",
                "link": "https://books.toscrape.com/catalogue/1000-places-to-see-before-you-die_1/index.html",
                "description": "Around the World, continent by continent, here is the best the world has to offer: 1,000 places guaranteed to give travelers the shivers. Sacred ruins, grand hotels, wildlife preserves, hilltop villages, snack shacks, castles, festivals, reefs, restaurants, cathedrals, hidden islands, opera houses, museums, and more. Each entry tells exactly why it's essential to visit. Th Around the World, continent by continent, here is the best the world has to offer: 1,000 places guaranteed to give travelers the shivers. Sacred ruins, grand hotels, wildlife preserves, hilltop villages, snack shacks, castles, festivals, reefs, restaurants, cathedrals, hidden islands, opera houses, museums, and more. Each entry tells exactly why it's essential to visit. Then come the nuts and bolts: addresses, websites, phone and fax numbers, best times to visit. Stop dreaming and get going.This hefty volume reminds vacationers that hot tourist spots are small percentage of what's worth seeing out there. A quick sampling: Venice's Cipriani Hotel; California's Monterey Peninsula; the Lewis and Clark Trail in Oregon; the Great Wall of China; Robert Louis Stevenson's home in Western Samoa; and the Alhambra in Andalusia, Spain. Veteran travel guide writer Schultz divides the book geographically, presenting a little less than a page on each location. Each entry lists exactly where to find the spot (e.g. Moorea is located \"12 miles/19 km northwest of Tahiti; 10 minutes by air, 1 hour by boat\") and when to go (e.g., if you want to check out The Complete Fly Fisher hotel in Montana, \"May and Sept.-Oct. offer productive angling in a solitary setting\"). This is an excellent resource for the intrepid traveler.Copyright 2003 Reed Business Information, Inc. ...more",
                "genre": "Travel",
                "rating": 4,
                "price": 26.45,
                "availability": True,
                "stock": 4,
                "upc": "228ba5e7577e1d49",
                "tax": 2,
                "reviews": 4,
                "scraped_at": "2025-10-01T14:46:42.485816Z"
            }
        }
    )

class BookSummaryResponse(BaseModel):
    """ Schema for a summary book response """
    id: int = Field(..., title="Book unique identifier")
    title: str = Field(..., title="Book title")
    type: str = Field(..., title="Book type")
    link: str = Field(..., title="Book link")
    genre: str = Field(..., title="Book genre")
    price: float = Field(..., title="Book price")
    rating: int = Field(..., title="Book rating")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": 992,
                "title": "1,000 Places to See Before You Die",
                "type": "Books",
                "link": "https://books.toscrape.com/catalogue/1000-places-to-see-before-you-die_1/index.html",
                "genre": "Travel",
                "price": 26.45,
                "rating": 4
            }
        }
    )

class BooksListResponse(BaseModel):
    """ Schema for a list of books response """
    books: List[BookSummaryResponse] = Field(..., description="Sumaries of books")
    total_count: int = Field(..., description="Total number of books")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "books": [
                    {
                        "id": 992,
                        "title": "1,000 Places to See Before You Die",
                        "type": "Books",
                        "link": "https://books.toscrape.com/catalogue/1000-places-to-see-before-you-die_1/index.html",
                        "genre": "Travel",
                        "price": 26.45,
                        "rating": 4
                    },
                    {
                        "id": 355,
                        "title": "13 Hours: The Inside Account of What Really Happened In Benghazi",
                        "type": "Books",
                        "link": "https://books.toscrape.com/catalogue/13-hours-the-inside-account-of-what-really-happened-in-benghazi_645/index.html",
                        "genre": "Nonfiction",
                        "price": 27.25,
                        "rating": 0
                    }
                ],
                "total_count": 2
            }
        }
    )

class BookResponse(BaseModel):
    """ Schema for a single book response """
    book: BookDetailsResponse = Field(..., description="A book details")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "book": {
                    "id": 992,
                    "title": "1,000 Places to See Before You Die",
                    "type": "Books",
                    "thumbnail": "https://books.toscrape.com/media/cache/9e/10/9e106f81f65b293e488718a4f54a6a3f.jpg",
                    "link": "https://books.toscrape.com/catalogue/1000-places-to-see-before-you-die_1/index.html",
                    "description": "Around the World, continent by continent, here is the best the world has to offer: 1,000 places guaranteed to give travelers the shivers. Sacred ruins, grand hotels, wildlife preserves, hilltop villages, snack shacks, castles, festivals, reefs, restaurants, cathedrals, hidden islands, opera houses, museums, and more. Each entry tells exactly why it's essential to visit. Th Around the World, continent by continent, here is the best the world has to offer: 1,000 places guaranteed to give travelers the shivers. Sacred ruins, grand hotels, wildlife preserves, hilltop villages, snack shacks, castles, festivals, reefs, restaurants, cathedrals, hidden islands, opera houses, museums, and more. Each entry tells exactly why it's essential to visit. Then come the nuts and bolts: addresses, websites, phone and fax numbers, best times to visit. Stop dreaming and get going.This hefty volume reminds vacationers that hot tourist spots are small percentage of what's worth seeing out there. A quick sampling: Venice's Cipriani Hotel; California's Monterey Peninsula; the Lewis and Clark Trail in Oregon; the Great Wall of China; Robert Louis Stevenson's home in Western Samoa; and the Alhambra in Andalusia, Spain. Veteran travel guide writer Schultz divides the book geographically, presenting a little less than a page on each location. Each entry lists exactly where to find the spot (e.g. Moorea is located \"12 miles/19 km northwest of Tahiti; 10 minutes by air, 1 hour by boat\") and when to go (e.g., if you want to check out The Complete Fly Fisher hotel in Montana, \"May and Sept.-Oct. offer productive angling in a solitary setting\"). This is an excellent resource for the intrepid traveler.Copyright 2003 Reed Business Information, Inc. ...more",
                    "genre": "Travel",
                    "rating": 4,
                    "price": 26.45,
                    "availability": True,
                    "stock": 4,
                    "upc": "228ba5e7577e1d49",
                    "tax": 2,
                    "reviews": 4,
                    "scraped_at": "2025-10-01T14:46:42.485816Z"
                }
            }
        }
    )