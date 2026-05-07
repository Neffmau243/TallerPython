import pytest

from app.core.database_check import check_mysql_connection


@pytest.mark.asyncio
async def test_mysql_server_connection() -> None:
    result = await check_mysql_connection()

    assert result.mysql_connected, result.error
