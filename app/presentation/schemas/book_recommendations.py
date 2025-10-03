from typing import List

from pydantic import BaseModel, Field, ConfigDict


class BookRecommendationSummaryResponse(BaseModel):
    """ Schema for a recommendation book summary response """
    id: int = Field(..., title="Book unique identifier")
    title: str = Field(..., title="Book title")
    type: str = Field(..., title="Book type")
    link: str = Field(..., title="Book link")
    genre: str = Field(..., title="Book genre")
    price: float = Field(..., title="Book price")
    rating: int = Field(..., title="Book rating")
    description: str = Field(..., title="Book description")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": 442,
                "title": "The High Mountains of Portugal",
                "type": "Books",
                "link": "https://books.toscrape.com/catalogue/the-high-mountains-of-portugal_547/index.html",
                "genre": "Fiction",
                "price": 50.69,
                "rating": 2,
                "description": "In Lisbon in 1904, a young man named Tomás discovers an old journal. It hints at the existence of an extraordinary artifact that—if he can find it—would redefine history. Traveling in one of Europe’s earliest automobiles, he sets out in search of this strange treasure.Thirty-five years later, a Portuguese pathologist devoted to the murder mysteries of Agatha Christie finds In Lisbon in 1904, a young man named Tomás discovers an old journal. It hints at the existence of an extraordinary artifact that—if he can find it—would redefine history. Traveling in one of Europe’s earliest automobiles, he sets out in search of this strange treasure.Thirty-five years later, a Portuguese pathologist devoted to the murder mysteries of Agatha Christie finds himself at the center of a mystery of his own and drawn into the consequences of Tomás’s quest.Fifty years on, a Canadian senator takes refuge in his ancestral village in northern Portugal, grieving the loss of his beloved wife. But he arrives with an unusual companion: a chimpanzee. And there the century-old quest will come to an unexpected conclusion.The High Mountains of Portugal—part quest, part ghost story, part contemporary fable—offers a haunting exploration of great love and great loss. Filled with tenderness, humor, and endless surprise, it takes the reader on a road trip through Portugal in the last century—and through the human soul. ...more"
            }
        }
    )

class BookRecommendationResponse(BaseModel):
    """ Schema for a single book recommendation with reason """
    book: BookRecommendationSummaryResponse = Field(..., description="Book details")
    reason: str = Field(..., description="AI-generated reason for recommendation")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "book": {
                    "id": 442,
                    "title": "The High Mountains of Portugal",
                    "type": "Books",
                    "link": "https://books.toscrape.com/catalogue/the-high-mountains-of-portugal_547/index.html",
                    "genre": "Fiction",
                    "price": 50.69,
                    "rating": 2,
                    "description": "In Lisbon in 1904, a young man named Tomás discovers an old journal. It hints at the existence of an extraordinary artifact that—if he can find it—would redefine history. Traveling in one of Europe’s earliest automobiles, he sets out in search of this strange treasure.Thirty-five years later, a Portuguese pathologist devoted to the murder mysteries of Agatha Christie finds In Lisbon in 1904, a young man named Tomás discovers an old journal. It hints at the existence of an extraordinary artifact that—if he can find it—would redefine history. Traveling in one of Europe’s earliest automobiles, he sets out in search of this strange treasure.Thirty-five years later, a Portuguese pathologist devoted to the murder mysteries of Agatha Christie finds himself at the center of a mystery of his own and drawn into the consequences of Tomás’s quest.Fifty years on, a Canadian senator takes refuge in his ancestral village in northern Portugal, grieving the loss of his beloved wife. But he arrives with an unusual companion: a chimpanzee. And there the century-old quest will come to an unexpected conclusion.The High Mountains of Portugal—part quest, part ghost story, part contemporary fable—offers a haunting exploration of great love and great loss. Filled with tenderness, humor, and endless surprise, it takes the reader on a road trip through Portugal in the last century—and through the human soul. ...more"
                },
                "reason": "This book offers a rich blend of travel, adventure, and mystery as it takes readers on a journey through Portugal across different time periods, making it a perfect match for someone seeking travel and adventure."
            }
        }
    )

class BookRecommendationsResponse(BaseModel):
    """ Schema for AI-powered book recommendations """
    recommendations: List[BookRecommendationResponse] = Field(..., description="AI-recommended books with reasons")
    total_count: int = Field(..., description="Total number of recommendations")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "recommendations": [
                    {
                        "book": {
                            "id": 442,
                            "title": "The High Mountains of Portugal",
                            "type": "Books",
                            "link": "https://books.toscrape.com/catalogue/the-high-mountains-of-portugal_547/index.html",
                            "genre": "Fiction",
                            "price": 50.69,
                            "rating": 2,
                            "description": "In Lisbon in 1904, a young man named Tomás discovers an old journal. It hints at the existence of an extraordinary artifact that—if he can find it—would redefine history. Traveling in one of Europe’s earliest automobiles, he sets out in search of this strange treasure.Thirty-five years later, a Portuguese pathologist devoted to the murder mysteries of Agatha Christie finds In Lisbon in 1904, a young man named Tomás discovers an old journal. It hints at the existence of an extraordinary artifact that—if he can find it—would redefine history. Traveling in one of Europe’s earliest automobiles, he sets out in search of this strange treasure.Thirty-five years later, a Portuguese pathologist devoted to the murder mysteries of Agatha Christie finds himself at the center of a mystery of his own and drawn into the consequences of Tomás’s quest.Fifty years on, a Canadian senator takes refuge in his ancestral village in northern Portugal, grieving the loss of his beloved wife. But he arrives with an unusual companion: a chimpanzee. And there the century-old quest will come to an unexpected conclusion.The High Mountains of Portugal—part quest, part ghost story, part contemporary fable—offers a haunting exploration of great love and great loss. Filled with tenderness, humor, and endless surprise, it takes the reader on a road trip through Portugal in the last century—and through the human soul. ...more"
                        },
                        "reason": "This book offers a rich blend of travel, adventure, and mystery as it takes readers on a journey through Portugal across different time periods, making it a perfect match for someone seeking travel and adventure."
                    },
                    {
                        "book": {
                            "id": 542,
                            "title": "A Summer In Europe",
                            "type": "Books",
                            "link": "https://books.toscrape.com/catalogue/a-summer-in-europe_458/index.html",
                            "genre": "Travel",
                            "price": 43.87,
                            "rating": 3,
                            "description": "On her thirtieth birthday, Gwendolyn Reese receives an unexpected present from her widowed Aunt Bea: a grand tour of Europe in the company of Bea's Sudoku and Mahjongg Club. The prospect isn't entirely appealing. But when the gift she is expecting--an engagement ring from her boyfriend--doesn't materialize, Gwen decides to go. At first, Gwen approaches the trip as if it's On her thirtieth birthday, Gwendolyn Reese receives an unexpected present from her widowed Aunt Bea: a grand tour of Europe in the company of Bea's Sudoku and Mahjongg Club. The prospect isn't entirely appealing. But when the gift she is expecting--an engagement ring from her boyfriend--doesn't materialize, Gwen decides to go. At first, Gwen approaches the trip as if it's the math homework she assigns her students, diligently checking monuments off her must-see list. But amid the bougainvillea and stunning vistas of southern Italy, something changes. Gwen begins to live in the moment--skipping down stone staircases in Capri, running her fingers over a glacier in view of the Matterhorn, racing through the Louvre, and taste-testing pastries at a Marseilles cafe. Reveling in every new experience--especially her attraction to a charismatic British physics professor--Gwen discovers that the ancient wonders around her are nothing compared to the renaissance unfolding within. . . \"A thinking woman's love story, it swept me away to breathtaking places with a cast of endearing characters I won't soon forget. Bravissima!\" Susan McBride, author of \"Little Black Dress\" Praise for Marilyn Brant's According to Jane \"A warm, witty and charmingly original story.\" --Susan Wiggs, \"New York Times \" bestselling author \"Brant infuses her sweetly romantic and delightfully clever tale with just the right dash of Austen-esque wit.\" \"Chicago Tribune\" \"An engaging read for all who have been through the long, dark, dating wars, and still believe there's sunshine, and a Mr. Darcy, at the end of the tunnel.\" --Cathy Lamb, author of \"Such a Pretty Face\"\" ...more"
                        },
                        "reason": "This book centers on a grand tour of Europe, filled with vivid descriptions of travel experiences and personal growth, making it an excellent choice for a travel and adventure enthusiast."
                    }
                ],
                "total_count": 2
            }
        }
    )

class BookRecommendationRequest(BaseModel):
    """ Schema for AI book recommendation request """
    query: str = Field(..., description="User's query describing what they're looking for", min_length=1)
    max_results: int = Field(default=5, description="Maximum number of recommendations", ge=1, le=20)

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "query": "I'm looking for a book about travel and adventure",
                "max_results": 5
            }
        }
    )