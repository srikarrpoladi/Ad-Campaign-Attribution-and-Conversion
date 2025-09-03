import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy import text
import os

# File paths
CLEAN_FILE = "/Downloads/Ad Campaign Attribution/data/processed/criteo_cleaned.csv"
DB_FILE = "data/criteo.db"

# Ensure data folder exists
os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)

#Setup database connection (SQLite)
engine = create_engine(f"sqlite:///{DB_FILE}")

#Load CSV in chunks
chunksize = 500_000  
i = 0

print("Loading cleaned CSV in chunks...")
for chunk in pd.read_csv(CLEAN_FILE, chunksize=chunksize):
    print(f"Loading chunk {i} ...")
    
    chunk[['click', 'conversion', 'attribution']] = chunk[['click', 'conversion', 'attribution']].fillna(0).astype(int)
    
    chunk.to_sql('criteo_impressions', engine, if_exists='append', index=False)
    
    i += 1

print("All chunks loaded successfully!")

#Create indexes (SQLite allows simple indexes)
with engine.connect() as conn:
    print("Creating indexes...")
    conn.execute(text("CREATE INDEX IF NOT EXISTS idx_uid ON criteo_impressions(uid);"))
    conn.execute(text("CREATE INDEX IF NOT EXISTS idx_conversion_id ON criteo_impressions(conversion_id);"))
    conn.execute(text("CREATE INDEX IF NOT EXISTS idx_campaign ON criteo_impressions(campaign);"))
    conn.execute(text("CREATE INDEX IF NOT EXISTS idx_timestamp ON criteo_impressions(timestamp);"))
    print("Indexes created successfully!")

#Validate data
query = "SELECT COUNT(*) as total_rows, COUNT(DISTINCT uid) as unique_users FROM criteo_impressions;"
result = pd.read_sql(query, engine)
print("Validation results:")
print(result)
