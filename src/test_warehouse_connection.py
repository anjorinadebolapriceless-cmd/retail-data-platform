import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load environment variables
load_dotenv()

# Read warehouse database settings
host = os.getenv("WAREHOUSE_DB_HOST")
port = os.getenv("WAREHOUSE_DB_PORT")
database = os.getenv("WAREHOUSE_DB_NAME")
username = os.getenv("WAREHOUSE_DB_USER")
password = os.getenv("WAREHOUSE_DB_PASSWORD")

# Create database connection URL
connection_url = (
    f"postgresql+psycopg2://{username}:{password}"
    f"@{host}:{port}/{database}"
)

# Create SQLAlchemy engine
engine = create_engine(connection_url)

# Test database connection
try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT current_database();"))
        print("Connected successfully!")
        print("Database:", result.scalar())

except Exception as error:
    print("Database connection failed.")
    print("Error:", error)

finally:
    engine.dispose()