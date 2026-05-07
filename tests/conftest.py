import asyncio

import pytest

from app.scripts.seed_data import seed_database


@pytest.fixture(scope="session", autouse=True)
def ensure_seed_data() -> None:
    asyncio.run(seed_database())
