import pandas as pd
import os

# --- File paths ---
raw_file = "/Users/srikarpoladi/Downloads/Ad Campaign Attribution/data/raw/pcb_dataset_final.tsv"
clean_file = "/Users/srikarpoladi/Downloads/Ad Campaign Attribution/data/processed/criteo_cleaned.csv"

# --- Ensure processed folder exists ---
os.makedirs("data/processed", exist_ok=True)

# --- Load TSV ---
print("Loading raw TSV dataset...")
df = pd.read_csv(raw_file, sep="\t")

# --- Initial inspection ---
print("Dataset shape:", df.shape)
print(df.head())
print(df.info())

# --- Replace -1 with NaN for easier SQL handling ---
cols_with_neg1 = ['conversion_timestamp', 'conversion_id']
df[cols_with_neg1] = df[cols_with_neg1].replace(-1, pd.NA)

# Ensure click/conversion/attribution columns are integers (0 or 1)
df[['click', 'conversion', 'attribution']] = df[['click', 'conversion', 'attribution']].fillna(0).astype(int)

# --- Optional: create derived column ---
# Time to conversion (NaN if no conversion)
df['time_to_conversion'] = df['conversion_timestamp'] - df['timestamp']

# --- Optional: ensure types ---
df = df.astype({
    'timestamp': 'Int64',
    'uid': 'Int64',
    'campaign': 'Int64',
    'conversion': 'Int64',
    'conversion_id': 'Int64',
    'attribution': 'Int64',
    'click': 'Int64',
    'click_pos': 'Int64',
    'click_nb': 'Int64',
    'cost': 'float',
    'cpo': 'float',
    'time_since_last_click': 'float',
    'cat1': 'Int64', 'cat2': 'Int64', 'cat3': 'Int64', 
    'cat4': 'Int64', 'cat5': 'Int64', 'cat6': 'Int64', 
    'cat7': 'Int64', 'cat8': 'Int64', 'cat9': 'Int64'
})

# --- Save cleaned CSV ---
df.to_csv(clean_file, index=False)
print(f"Cleaned dataset saved to: {clean_file}")
