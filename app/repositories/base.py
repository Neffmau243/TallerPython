from collections.abc import Mapping
from typing import Generic, TypeVar

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import class_mapper


ModelType = TypeVar("ModelType")
ModelData = Mapping[str, object]


class BaseRepository(Generic[ModelType]):
    def __init__(self, model: type[ModelType], pk_name: str) -> None:
        self.model = model
        self.pk_name = pk_name
        self._writable_fields: frozenset[str] | None = None

    @property
    def writable_fields(self) -> frozenset[str]:
        if self._writable_fields is None:
            mapper = class_mapper(self.model)
            self._writable_fields = frozenset(
                column_attr.key
                for column_attr in mapper.column_attrs
                if not any(column.primary_key for column in column_attr.columns)
            )
        return self._writable_fields

    async def get_by_id(
        self,
        db: AsyncSession,
        item_id: int,
    ) -> ModelType | None:
        primary_key = getattr(self.model, self.pk_name)
        result = await db.execute(select(self.model).where(primary_key == item_id))
        return result.scalars().first()

    async def list(
        self,
        db: AsyncSession,
        *,
        offset: int = 0,
        limit: int = 100,
    ) -> list[ModelType]:
        result = await db.execute(select(self.model).offset(offset).limit(limit))
        return list(result.scalars().all())

    async def create(self, db: AsyncSession, data: ModelData) -> ModelType:
        model_data = self._validate_model_data(data)
        entity = self.model(**model_data)
        db.add(entity)
        await db.flush()
        await db.refresh(entity)
        return entity

    async def update(
        self,
        db: AsyncSession,
        entity: ModelType,
        data: ModelData,
    ) -> ModelType:
        model_data = self._validate_model_data(data)
        for field, value in model_data.items():
            setattr(entity, field, value)
        await db.flush()
        await db.refresh(entity)
        return entity

    async def delete(self, db: AsyncSession, entity: ModelType) -> None:
        await db.delete(entity)
        await db.flush()

    async def count(self, db: AsyncSession) -> int:
        result = await db.execute(select(func.count()).select_from(self.model))
        return int(result.scalar_one())

    def _validate_model_data(self, data: ModelData) -> dict[str, object]:
        invalid_fields = set(data) - self.writable_fields
        if invalid_fields:
            invalid = ", ".join(sorted(invalid_fields))
            allowed = ", ".join(sorted(self.writable_fields))
            raise ValueError(
                f"Campos invalidos para {self.model.__name__}: {invalid}. "
                f"Campos permitidos: {allowed}"
            )
        return dict(data)
