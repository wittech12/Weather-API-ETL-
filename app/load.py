import os
import logging
from dotenv import load_dotenv
from sqlalchemy import create_engine, MetaData, Table, Column, String, Float, DateTime
from sqlalchemy.dialects.postgresql import insert

logger = logging.getLogger(__name__)

def get_db_engine():
    """Loads environment variables and initializes the SQLAlchemy database engine."""
    load_dotenv()
    db_user = os.getenv("user_name")
    db_password = os.getenv("password")
    db_name = os.getenv("db_name", "my_first_database")
    db_host = os.getenv("db_host", "localhost")
    
    db_url = f"postgresql://{db_user}:{db_password}@{db_host}:5432/{db_name}"
    return create_engine(db_url)

def upsert_weather_data(records: list[dict], table_name: str = "weather_hourly"):
    """Inserts or updates weather records into the PostgreSQL database."""
    if not records:
        logger.warning("No records provided to load. Skipping database operation.")
        return

    logger.info(f"Connecting to database and preparing UPSERT for table '{table_name}'...")
    engine = get_db_engine()
    metadata = MetaData()
    
    weather_table = Table(
        table_name,
        metadata,
        Column("location_name", String, primary_key=True),
        Column("timestamp", DateTime(timezone=True), primary_key=True),
        Column("temperature_c", Float),
        Column("precipitation_prob", Float),
        Column("wind_speed_kph", Float),
        Column("extracted_at", DateTime(timezone=True)),
        extend_existing=True
    )
    
    metadata.create_all(engine)
    
    stmt = insert(weather_table).values(records)
    upsert_stmt = stmt.on_conflict_do_update(
        index_elements=['location_name', 'timestamp'],
        set_=dict(
            temperature_c=stmt.excluded.temperature_c,
            precipitation_prob=stmt.excluded.precipitation_prob,
            wind_speed_kph=stmt.excluded.wind_speed_kph,
            extracted_at=stmt.excluded.extracted_at
        )
    )
    
    try:
        with engine.begin() as conn:
            conn.execute(upsert_stmt)
        logger.info(f"Successfully upserted {len(records)} records into PostgreSQL!")
    except Exception as e:
        logger.error(f"Database insertion failed: {str(e)}", exc_info=True)
        raise