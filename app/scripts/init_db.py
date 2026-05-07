import asyncio

from app.core.database_admin import init_database


async def main() -> None:
    try:
        database_name = await init_database()
    except Exception as exc:
        print(f"Database initialization failed: {exc}")
        raise SystemExit(1) from exc

    print(f"Database ready: {database_name}")


if __name__ == "__main__":
    asyncio.run(main())
