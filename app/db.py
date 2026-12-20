from typing import NamedTuple

from loguru import logger
from mysql.connector import pooling

from app.settings import settings

_pool: pooling.MySQLConnectionPool | None = None


class QueryResult(NamedTuple):
    rows: list[dict]        # SELECT ke rows, {"column": value} dict ke roop mein
    rowcount: int           # UPDATE / DELETE se kitni rows badli
    lastrowid: int | None   # INSERT se bani nayi row ka id


def open_pool() -> None:
    """App start hote waqt ek baar chalta hai (main.py ke lifespan se)."""
    global _pool
    _pool = pooling.MySQLConnectionPool(
        pool_name="shortener",
        pool_size=settings.db_pool_size,
        host=settings.db_host,
        port=settings.db_port,
        user=settings.db_user,
        password=settings.db_password,
        database=settings.db_name,
        autocommit=True,  # har query turant save, commit() likhne ki zaroorat nahi
    )
    logger.info(f"db pool ready: {settings.db_user}@{settings.db_host}:{settings.db_port}/{settings.db_name}")


def run_query(sql: str, params: tuple = ()) -> QueryResult:

    logger.info(f"sql {sql} params={params}")
    conn = _pool.get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(sql, params)
        rows = cursor.fetchall() if cursor.with_rows else []
        return QueryResult(rows, cursor.rowcount, cursor.lastrowid)
    finally:
        conn.close() 
