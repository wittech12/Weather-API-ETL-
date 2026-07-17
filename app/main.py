import sys
import logging
from extract import extract_hourly_weather
from transform import transform_hourly_weather
from load import upsert_weather_data

# Configure root logger with timestamps and severity levels
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

def run_pipeline():
    """Orchestrates the End-to-End Weather ETL Pipeline."""
    logger.info("=== Starting Weather ETL Pipeline ===")
    
    # Pipeline Configuration
    LOCATION_NAME = "Manila"
    LATITUDE = 14.6007
    LONGITUDE = 120.9820
    START_DATE = "2026-06-27"
    END_DATE = "2026-07-11"
    TIMEZONE = "Asia/Singapore"
    
    try:
        # 1. EXTRACT
        raw_data = extract_hourly_weather(
            latitude=LATITUDE,
            longitude=LONGITUDE,
            start_date=START_DATE,
            end_date=END_DATE,
            timezone=TIMEZONE
        )
        
        # 2. TRANSFORM
        clean_records = transform_hourly_weather(
            raw_df=raw_data,
            location_name=LOCATION_NAME
        )
        
        # 3. LOAD
        upsert_weather_data(
            records=clean_records,
            table_name="weather_hourly"
        )
        
        logger.info("=== Pipeline Executed Successfully! ===")
        
    except Exception as e:
        logger.error(f"Pipeline failed with critical error: {str(e)}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    run_pipeline()