from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class BookUpdateResponse(BaseModel):
    """ Schema for a recomendation book response """
    price: float = Field(..., title="Book price")
    rating: int = Field(..., title="Book rating")
    scraped_at: datetime = Field(..., title="Book update time")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "price": 26.95,
                "rating": 5,
                "scraped_at": "2025-10-01T13:05:18.969020Z"
            }
        }
    )

class BookUpdateSummaryResponse(BaseModel):
    """ Schema for a update book response """
    id: int = Field(..., title="Book unique identifier")
    title: str = Field(..., title="Book title")
    type: str = Field(..., title="Book type")
    link: str = Field(..., title="Book link")
    genre: str = Field(..., title="Book genre")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": 992,
                "title": "1,000 Places to See Before You Die",
                "type": "Books",
                "link": "https://books.toscrape.com/catalogue/1000-places-to-see-before-you-die_1/index.html",
                "genre": "Travel"
            }
        }
    )


class BookEvolutionResponse(BaseModel):
    """ Schema for a single book recommendation with reason """
    book: BookUpdateSummaryResponse = Field(..., description="Book summary")
    updates: list[BookUpdateResponse] = Field(..., description="Book updates")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "book": {
                    "id": 992,
                    "title": "1,000 Places to See Before You Die",
                    "type": "Books",
                    "link": "https://books.toscrape.com/catalogue/1000-places-to-see-before-you-die_1/index.html",
                    "genre": "Travel"
                },
                "updates": [
                    {
                        "price": 26.45,
                        "rating": 4,
                        "scraped_at": "2025-10-01T14:46:42.485816Z"
                    },
                    {
                        "price": 26.95,
                        "rating": 5,
                        "scraped_at": "2025-10-01T13:05:18.969020Z"
                    }
                ]
            }
        }
    )