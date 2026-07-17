import os
from dotenv import load_dotenv
import pandas as pd
from sqlalchemy import create_engine

# 1. Load credentials from your existing .env file
load_dotenv()
db_user = os.getenv("user_name")
db_password = os.getenv("password")
db_name = os.getenv("db_name", "my_first_database")
db_host = os.getenv("db_host", "localhost")

DATABASE_URL = f"postgresql://{db_user}:{db_password}@{db_host}:5432/{db_name}"
engine = create_engine(DATABASE_URL)

# 2. Write your SQL query
query = """
    SELECT location_name, timestamp, temperature_c, precipitation_prob, wind_speed_kph 
    FROM weather_hourly 
    ORDER BY timestamp DESC 
    LIMIT 24;
"""

# 3. Load directly into a Pandas DataFrame
df = pd.read_sql(query, engine)

# Configure Pandas to show all columns clearly
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

print(f"\n--- Latest 24 Hours of Weather Data for {df['location_name'].iloc[0] if not df.empty else 'Unknown'} ---")
print(df)