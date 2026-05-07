from dataclasses import dataclass
from typing import Any

import asyncmy
from sqlalchemy.engine import make_url

from app.core.config import Settings, get_settings


PROJECT_TABLES = (
    "clientes",
    "vehiculos",
    "usuarios",
    "servicios",
    "metodos_pago",
    "pagos",
)


@dataclass(frozen=True)
class DatabaseCheckResult:
    mysql_connected: bool
    database_exists: bool
    existing_tables: tuple[str, ...]
    missing_tables: tuple[str, ...]
    mysql_version: str | None = None
    error: str | None = None

    @property
    def tables_ready(self) -> bool:
        return not self.missing_tables

    @property
    def ready(self) -> bool:
        return self.mysql_connected and self.database_exists and self.tables_ready

    def as_dict(self) -> dict[str, Any]:
        return {
            "mysql_connected": self.mysql_connected,
            "database_exists": self.database_exists,
            "existing_tables": list(self.existing_tables),
            "missing_tables": list(self.missing_tables),
            "mysql_version": self.mysql_version,
            "ready": self.ready,
            "error": self.error,
        }


async def check_mysql_connection(settings: Settings | None = None) -> DatabaseCheckResult:
    settings = settings or get_settings()
    url = make_url(settings.database_url)
    database_name = url.database or settings.MYSQL_DATABASE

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
        return DatabaseCheckResult(
            mysql_connected=False,
            database_exists=False,
            existing_tables=(),
            missing_tables=PROJECT_TABLES,
            error=str(exc),
        )

    try:
        async with connection.cursor() as cursor:
            await cursor.execute("SELECT VERSION()")
            version_row = await cursor.fetchone()
            mysql_version = version_row[0] if version_row else None

            await cursor.execute(
                "SELECT SCHEMA_NAME "
                "FROM information_schema.SCHEMATA "
                "WHERE SCHEMA_NAME = %s",
                (database_name,),
            )
            database_exists = await cursor.fetchone() is not None

            existing_tables: tuple[str, ...] = ()
            if database_exists:
                table_placeholders = ", ".join(["%s"] * len(PROJECT_TABLES))
                await cursor.execute(
                    "SELECT TABLE_NAME "
                    "FROM information_schema.TABLES "
                    "WHERE TABLE_SCHEMA = %s "
                    f"AND TABLE_NAME IN ({table_placeholders})",
                    (database_name, *PROJECT_TABLES),
                )
                existing_tables = tuple(sorted(row[0] for row in await cursor.fetchall()))

            missing_tables = tuple(
                table_name for table_name in PROJECT_TABLES if table_name not in existing_tables
            )

        return DatabaseCheckResult(
            mysql_connected=True,
            database_exists=database_exists,
            existing_tables=existing_tables,
            missing_tables=missing_tables,
            mysql_version=mysql_version,
        )
    except Exception as exc:
        return DatabaseCheckResult(
            mysql_connected=True,
            database_exists=False,
            existing_tables=(),
            missing_tables=PROJECT_TABLES,
            error=str(exc),
        )
    finally:
        connection.close()
