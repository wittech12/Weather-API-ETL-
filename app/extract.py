import logging
import openmeteo_requests
import pandas as pd
import requests_cache
from retry_requests import retry

logger = logging.getLogger(__name__)

def get_openmeteo_client():
    """Configures API client with caching and retry logic."""
    cache_session = requests_cache.CachedSession('.cache', expire_after=-1)
    retry_session = retry(cache_session, retries=5, backoff_factor=0.2)
    return openmeteo_requests.Client(session=retry_session)

def extract_hourly_weather(latitude: float, longitude: float, start_date: str, end_date: str, timezone: str = "Asia/Singapore") -> pd.DataFrame:
    """Fetches raw hourly weather data from Open-Meteo and returns a Pandas DataFrame."""
    client = get_openmeteo_client()
    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": ["temperature_2m", "precipitation", "wind_speed_10m"],
        "timezone": timezone,
    }
    
    logger.info(f"Extracting weather data for coordinates ({latitude}, {longitude})...")
    responses = client.weather_api(url, params=params)
    response = responses[0]
    
    logger.debug(f"Target location timezone: {response.Timezone().decode()}")
    
    hourly = response.Hourly()
    hourly_data = {
        "date": pd.date_range(
            start=pd.to_datetime(hourly.Time(), unit="s", utc=True),
            end=pd.to_datetime(hourly.TimeEnd(), unit="s", utc=True),
            freq=pd.Timedelta(seconds=hourly.Interval()),
            inclusive="left"
        ).tz_convert(response.Timezone().decode())
    }
    
    hourly_data["temperature_2m"] = hourly.Variables(0).ValuesAsNumpy()
    hourly_data["precipitation"] = hourly.Variables(1).ValuesAsNumpy()
    hourly_data["wind_speed_10m"] = hourly.Variables(2).ValuesAsNumpy()
    
    raw_df = pd.DataFrame(data=hourly_data)
    logger.info(f"Successfully extracted {len(raw_df)} raw hourly records.")
    return raw_df