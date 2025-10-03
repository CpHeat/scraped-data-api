from typing import List

from pydantic import BaseModel, Field, ConfigDict


class GenreResponse(BaseModel):
    """ Schema for a genre response """
    genre_id: int = Field(..., title="Genre unique identifier")
    genre: str = Field(..., title="Genre")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "genre_id": 1,
                "genre": "Romance"
            }
        }
    )

class GenresListResponse(BaseModel):
    """ Schema for a list of genres response """
    genres: List[GenreResponse] = Field(..., description="List of genres")
    total_count: int = Field(..., description="Total number of genres")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "genres": [
                    {
                        "genre_id": 1,
                        "genre": "Romance"
                    }
                ],
                "total_count": 15
            }
        }
    )