import re

import asyncmy
from sqlalchemy import text
from sqlalchemy.engine import make_url

from app.core.config import Settings, get_settings
from app.core.database import create_database_tables, engine


_MYSQL_IDENTIFIER = re.compile(r"^[A-Za-z0-9_$]+$")


def _quote_mysql_identifier(identifier: str) -> str:
    if not _MYSQL_IDENTIFIER.fullmatch(identifier):
        raise ValueError(f"Invalid MySQL identifier: {identifier!r}")
    return f"`{identifier}`"


def _database_name(settings: Settings) -> str:
    url_database = make_url(settings.database_url).database
    return url_database or settings.MYSQL_DATABASE


async def create_database_if_not_exists(settings: Settings | None = None) -> str:
    settings = settings or get_settings()
    url = make_url(settings.database_url)
    database_name = _database_name(settings)

    try:
        connection = await asyncmy.connect(
            host=url.host or settings.MYSQL_HOST,
            port=url.port or settings.MYSQL_PORT,
            user=url.username or settings.MYSQL_USER,
            password=url.password or settings.MYSQL_PASSWORD,
            charset=settings.MYSQL_CHARSET,
            autocommit=True,
        )
    except Exception as exc:
        raise RuntimeError(
            "No se pudo conectar a MySQL. Revisa MYSQL_HOST, MYSQL_PORT, "
            "MYSQL_USER, MYSQL_PASSWORD o DATABASE_URL en el archivo .env."
        ) from exc

    try:
        async with connection.cursor() as cursor:
            await cursor.execute(
                "SELECT SCHEMA_NAME "
                "FROM information_schema.SCHEMATA "
                "WHERE SCHEMA_NAME = %s",
                (database_name,),
            )
            if await cursor.fetchone() is None:
                await cursor.execute(
                    "CREATE DATABASE "
                    f"{_quote_mysql_identifier(database_name)} "
                    f"CHARACTER SET {settings.MYSQL_CHARSET} "
                    f"COLLATE {settings.MYSQL_COLLATION}"
                )
    finally:
        connection.close()

    return database_name


async def init_database() -> str:
    database_name = await create_database_if_not_exists()
    await create_database_tables()
    await ensure_database_schema(database_name)
    return database_name


async def ensure_database_schema(database_name: str | None = None) -> None:
    settings = get_settings()
    database_name = database_name or _database_name(settings)

    async with engine.begin() as connection:
        estado_column = await connection.execute(
            text(
                "SELECT COUNT(*) "
                "FROM information_schema.COLUMNS "
                "WHERE TABLE_SCHEMA = :database_name "
                "AND TABLE_NAME = 'clientes' "
                "AND COLUMN_NAME = 'estado'"
            ),
            {"database_name": database_name},
        )
        if int(estado_column.scalar_one()) == 0:
            await connection.execute(
                text(
                    "ALTER TABLE clientes "
                    "ADD COLUMN estado VARCHAR(20) NOT NULL DEFAULT 'activo'"
                )
            )

        estado_index = await connection.execute(
            text(
                "SELECT COUNT(*) "
                "FROM information_schema.STATISTICS "
                "WHERE TABLE_SCHEMA = :database_name "
                "AND TABLE_NAME = 'clientes' "
                "AND INDEX_NAME = 'ix_clientes_estado'"
            ),
            {"database_name": database_name},
        )
        if int(estado_index.scalar_one()) == 0:
            await connection.execute(text("CREATE INDEX ix_clientes_estado ON clientes (estado)"))
