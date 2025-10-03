from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class ErrorResponse(BaseModel):
    """Schema for error responses"""
    detail: str = Field(..., description="Error message")
    error_code: Optional[str] = Field(None, description="Error code for client handling")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "detail": "No genre with this id exists",
                "error_code": "GENRE_DONT_EXISTS"
            }
        }
    )