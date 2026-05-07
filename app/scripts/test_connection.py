import asyncio
import json

from app.core.config import get_settings
from app.core.database_check import check_mysql_connection


async def main() -> None:
    settings = get_settings()
    result = await check_mysql_connection(settings)

    safe_config = {
        "host": settings.MYSQL_HOST,
        "port": settings.MYSQL_PORT,
        "user": settings.MYSQL_USER,
        "database": settings.MYSQL_DATABASE,
        "database_url_override": bool(settings.DATABASE_URL),
        "password_configured": bool(settings.MYSQL_PASSWORD),
    }

    print("MySQL config:")
    print(json.dumps(safe_config, indent=2))
    print("Connection check:")
    print(json.dumps(result.as_dict(), indent=2, default=str))

    if not result.mysql_connected:
        raise SystemExit(1)


if __name__ == "__main__":
    asyncio.run(main())
