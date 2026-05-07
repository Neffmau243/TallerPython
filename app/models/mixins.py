from app.core.config import get_settings


settings = get_settings()

MYSQL_TABLE_ARGS = {
    "mysql_engine": "InnoDB",
    "mysql_charset": settings.MYSQL_CHARSET,
    "mysql_collate": settings.MYSQL_COLLATION,
}
