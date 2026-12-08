
import os
from dotenv import load_dotenv
from sqlalchemy.engine import URL

# Load environment variables from the project root
load_dotenv()

def get_database_url(database_type):
    """Build a database connection URL from environment variables."""

    prefix = database_type.upper()

    host = os.getenv(f"{prefix}_DB_HOST")
    port = os.getenv(f"{prefix}_DB_PORT")
    database = os.getenv(f"{prefix}_DB_NAME")
    username = os.getenv(f"{prefix}_DB_USER")
    password = os.getenv(f"{prefix}_DB_PASSWORD")

    required_values = {
        "host": host,
        "port": port,
        "database": database,
        "username": username,
        "password": password,
    }

    missing = [
        name for name, value in required_values.items()
        if not value
    ]

    if missing:
        raise ValueError(
            f"Missing {prefix} database settings: {', '.join(missing)}"
        )

    return URL.create(
        drivername="postgresql+psycopg2",
        username=username,
        password=password,
        host=host,
        port=int(port),
        database=database,
    )