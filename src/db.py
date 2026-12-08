
from sqlalchemy import create_engine, text
from src.config import get_database_url


def create_warehouse_engine():
    """Create a connection to the local data warehouse."""

    database_url = get_database_url("WAREHOUSE")

    return create_engine(
        database_url,
        pool_pre_ping=True,
        pool_recycle=1800,
        echo=False,
    )


def test_warehouse_connection():
    """Test the local warehouse connection."""

    engine = create_warehouse_engine()

    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT current_database();")
            )

            database_name = result.scalar()

            print("Warehouse connection successful!")
            print(f"Connected database: {database_name}")

    except Exception as error:
        print("Warehouse connection failed.")
        print(f"Error: {error}")

    finally:
        engine.dispose()


if __name__ == "__main__":
    test_warehouse_connection()
