import logging
from datetime import datetime, timezone
import pandas as pd

logger = logging.getLogger(__name__)

def transform_hourly_weather(raw_df: pd.DataFrame, location_name: str) -> list[dict]:
    """Cleans, renames, and formats raw weather data for database insertion."""
    logger.info(f"Transforming data for location: {location_name}...")
    
    if raw_df.empty:
        logger.warning("Received empty DataFrame for transformation. Proceeding with 0 records.")
        return []
    
    df = raw_df.copy()
    
    # Add business metadata
    df["location"] = location_name
    df["extracted_at"] = datetime.now(timezone.utc)
    
    # Align column names with the PostgreSQL table schema
    df = df.rename(columns={
        "location": "location_name",
        "date": "timestamp",
        "temperature_2m": "temperature_c",
        "precipitation": "precipitation_prob",
        "wind_speed_10m": "wind_speed_kph"
    })
    
    expected_columns = [
        "location_name", "timestamp", "temperature_c", 
        "precipitation_prob", "wind_speed_kph", "extracted_at"
    ]
    df = df[expected_columns]
    
    records = df.to_dict(orient="records")
    logger.info(f"Transformation complete. Prepared {len(records)} records for loading.")
    return records