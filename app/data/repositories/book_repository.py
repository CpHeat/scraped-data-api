from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_
from sqlalchemy.orm import selectinload, load_only

from app.data.models.book import BookModel, BookUpdatesModel
from app.domain.entities.book_interface import IBook, IBookSummary, IBookRecommendation, IBookUpdateSummary, IBookUpdate
from app.domain.ports.repositories.book_repository_interface import IBookRepository


class BookRepository(IBookRepository):

    def __init__(self, session: AsyncSession):
        self._session = session

    def _latest_update_subquery(self):
        """Subquery to get the latest update for each book"""
        return (
            select(
                BookUpdatesModel.book_id,
                func.max(BookUpdatesModel.scraped_at).label('max_scraped_at')
            )
            .group_by(BookUpdatesModel.book_id)
            .subquery()
        )

    async def get_all_paginated(self, limit: int=10, offset: int=0) -> list[IBookSummary]:
        # Charge seulement les champs nécessaires pour IBookSummary
        # SQL généré: SELECT books.id, books.title, books.type, books.link, books.genre FROM books
        stmt = (select(BookModel)
            .options(
                load_only(
                    BookModel.id,
                    BookModel.title,
                    BookModel.type,
                    BookModel.link,
                    BookModel.genre
                ),
                selectinload(BookModel.updates).load_only(
                    BookUpdatesModel.price,
                    BookUpdatesModel.rating,
                    BookUpdatesModel.scraped_at
                )
            )
            .limit(limit)
            .offset(offset)
            .order_by(BookModel.title))
        result = await self._session.execute(stmt)
        models = result.scalars().all()

        return [self._summary_model_to_entity(model) for model in models] if models else []

    async def get_by_title(self, title: str) -> list[IBookSummary]:
        stmt = (select(BookModel)
            .options(
                load_only(
                    BookModel.id,
                    BookModel.title,
                    BookModel.type,
                    BookModel.link,
                    BookModel.genre
                ),
                selectinload(BookModel.updates).load_only(
                    BookUpdatesModel.price,
                    BookUpdatesModel.rating,
                    BookUpdatesModel.scraped_at
                )
            )
            .where(func.lower(BookModel.title).like(f"%{title.lower()}%"))
            .order_by(BookModel.title))
        result = await self._session.execute(stmt)
        models = result.scalars().all()

        return [self._summary_model_to_entity(model) for model in models] if models else []

    async def get_by_availability(self, available: bool) -> list[IBookSummary]:
        stmt = (select(BookModel)
            .options(
        load_only(
                BookModel.id,
                    BookModel.title,
                    BookModel.type,
                    BookModel.link,
                    BookModel.genre,
                    BookModel.availability
                ),
                selectinload(BookModel.updates).load_only(
                    BookUpdatesModel.price,
                    BookUpdatesModel.rating,
                    BookUpdatesModel.scraped_at
                )
            )
            .where(BookModel.availability.is_(available))
            .order_by(BookModel.title))
        result = await self._session.execute(stmt)
        models = result.scalars().all()

        return [self._summary_model_to_entity(model) for model in models] if models else []

    async def get_by_genre(self, genre: str) -> list[IBookSummary]:
        stmt = (select(BookModel)
            .options(
                load_only(
                BookModel.id,
                BookModel.title,
                BookModel.type,
                BookModel.link,
                BookModel.genre
            ),
            selectinload(BookModel.updates).load_only(
                BookUpdatesModel.price,
                BookUpdatesModel.rating,
                BookUpdatesModel.scraped_at
            )
        )
        .where(func.lower(BookModel.genre)
        .like(f"%{genre.lower()}%"))
        .order_by(BookModel.title))
        result = await self._session.execute(stmt)
        models = result.scalars().all()

        return [self._summary_model_to_entity(model) for model in models] if models else []

    async def get_by_price(self, price_min: float, price_max: float) -> list[IBookSummary]:
        latest_update = self._latest_update_subquery()

        stmt = (select(BookModel)
            .join(BookUpdatesModel, BookModel.id == BookUpdatesModel.book_id)
            .join(
                latest_update,
                and_(
                    BookUpdatesModel.book_id == latest_update.c.book_id,
                    BookUpdatesModel.scraped_at == latest_update.c.max_scraped_at
                )
            )
            .options(
                load_only(
                    BookModel.id,
                    BookModel.title,
                    BookModel.type,
                    BookModel.link,
                    BookModel.genre
                ),
                selectinload(BookModel.updates).load_only(
                    BookUpdatesModel.price,
                    BookUpdatesModel.rating,
                    BookUpdatesModel.scraped_at
                )
            )
            .where(
                BookUpdatesModel.price >= price_min * 100,
                BookUpdatesModel.price <= price_max * 100
            )
            .order_by(BookModel.title))
        result = await self._session.execute(stmt)
        models = result.scalars().all()

        return [self._summary_model_to_entity(model) for model in models] if models else []

    async def get_by_rating(self, rating_min: int, rating_max: int) -> list[IBookSummary]:
        latest_update = self._latest_update_subquery()

        stmt = (select(BookModel)
            .join(BookUpdatesModel, BookModel.id == BookUpdatesModel.book_id)
            .join(
                latest_update,
                and_(
                    BookUpdatesModel.book_id == latest_update.c.book_id,
                    BookUpdatesModel.scraped_at == latest_update.c.max_scraped_at
                )
            )
            .options(
            load_only(
                BookModel.id,
                BookModel.title,
                BookModel.type,
                BookModel.link,
                BookModel.genre
            ),
            selectinload(BookModel.updates).load_only(
                BookUpdatesModel.price,
                BookUpdatesModel.rating,
                BookUpdatesModel.scraped_at
            )
        )
        .where(
BookUpdatesModel.rating >= rating_min,
            BookUpdatesModel.rating <= rating_max
        )
        .order_by(BookModel.title))
        result = await self._session.execute(stmt)
        models = result.scalars().all()

        return [self._summary_model_to_entity(model) for model in models] if models else []

    async def get_details(self, id: int) -> IBook|None:
        stmt = (select(BookModel)
            .options(selectinload(BookModel.updates))
            .where(BookModel.id == id))
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()

        return self._model_to_entity(model) if model else None

    async def search_by_similarity(self, query_embedding: list[float], limit: int = 10) -> list[IBookRecommendation]:
        """Search books by vector similarity using cosine distance"""
        stmt = (select(BookModel)
            .options(selectinload(BookModel.updates))
            .order_by(BookModel.description_embedding.cosine_distance(query_embedding))
            .limit(limit)
        )
        result = await self._session.execute(stmt)
        models = result.scalars().all()

        return [self._recommendation_model_to_entity(model) for model in models] if models else []

    async def get_evolution(self, id: int, limit: int = 10) -> (IBookUpdateSummary, list[IBookUpdate]):
        stmt = (select(BookModel)
                .options(
            load_only(
                BookModel.id,
                BookModel.title,
                BookModel.type,
                BookModel.link,
                BookModel.genre
            ),
            selectinload(BookModel.updates).load_only(
                BookUpdatesModel.price,
                BookUpdatesModel.rating,
                BookUpdatesModel.scraped_at
            )
        )
        .where(BookModel.id == id))
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()

        return self._update_model_to_entity(model, limit) if model else None

    def _model_to_entity(self, model: BookModel) -> IBook:
        latest_update = self._get_latest_update(model)

        return IBook(
            id=model.id,
            title=model.title,
            type=model.type,
            thumbnail=model.thumbnail,
            link=model.link,
            description=model.description,
            genre=model.genre,
            rating=latest_update.rating,
            price=latest_update.price/100,
            availability=model.availability,
            stock=latest_update.stock,
            upc=model.upc,
            tax=latest_update.tax,
            reviews=latest_update.reviews,
            scraped_at=latest_update.scraped_at,
        )

    def _summary_model_to_entity(self, model: BookModel) -> IBookSummary:
        latest_update = self._get_latest_update(model)

        return IBookSummary(
            id=model.id,
            title=model.title,
            type=model.type,
            link=model.link,
            genre=model.genre,
            price=latest_update.price/100,
            rating=latest_update.rating
        )

    def _recommendation_model_to_entity(self, model: BookModel) -> IBookRecommendation:
        latest_update = self._get_latest_update(model)

        return IBookRecommendation(
            id=model.id,
            title=model.title,
            type=model.type,
            link=model.link,
            genre=model.genre,
            price=latest_update.price/100,
            rating=latest_update.rating,
            description=model.description,
        )

    def _update_model_to_entity(self, model: BookModel, limit: int = 10) -> (IBookUpdateSummary, list[IBookUpdate]):
        updates = []
        summary = IBookUpdateSummary(
            id=model.id,
            title=model.title,
            type=model.type,
            link=model.link,
            genre=model.genre
        )

        for update in model.updates[:limit]:
            updates.append(
                IBookUpdate(
                    price=update.price/100,
                    rating=update.rating,
                    scraped_at=update.scraped_at
                )
            )

        return summary, updates

    def _get_latest_update(self, model: BookModel) -> BookUpdatesModel:
        """Extract latest update from model"""
        return model.updates[0]