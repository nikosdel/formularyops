import logging

import psycopg

logger = logging.getLogger("uvicorn.error")


def is_available() -> bool:
    # psycopg reads PGHOST, PGUSER, PGPASSWORD and PGDATABASE from the environment.
    try:
        with psycopg.connect(connect_timeout=2) as connection:
            connection.execute("SELECT 1")
        return True
    except psycopg.OperationalError as error:
        logger.warning("Database is not available: %s", error)
        return False
