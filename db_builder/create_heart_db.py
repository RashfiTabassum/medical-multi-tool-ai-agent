import os
import pandas as pd
from utils import load_csv, save_to_sqlite # from utilis.py import the two functions

RAW_DATA_PATH = "C:\\Users\\Asus\\Documents\\medical agent\\data\\raw\\heart.csv" 
DB_PATH = "C:\\Users\\Asus\\Documents\\medical agent\\data\\processed\\heart_disease.db"
TABLE_NAME = "heart_disease"

def create_heart_db():
    # Load CSV into DataFrame
    df = load_csv(RAW_DATA_PATH)

    # OPTIONAL CLEANING: Ensure numeric columns are correct
    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns # get numeric columns and convert them to numeric type if they are not
    for col in numeric_cols: 
        df[col] = pd.to_numeric(df[col], errors="coerce") # coerce means that if conversion fails, it will be set to NaN

    # Save into SQLite
    save_to_sqlite(df, DB_PATH, TABLE_NAME)

if __name__ == "__main__":
    create_heart_db() # call the function to create the heart disease database
    print("[SUCCESS] heart_disease.db created successfully.")


# Loads the CSV
# Cleans numerical columns
# Creates a SQLite DB
# Creates a table named heart_disease