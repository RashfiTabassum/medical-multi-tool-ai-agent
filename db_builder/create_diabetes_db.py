import os
import pandas as pd
from utils import load_csv, save_to_sqlite # from utilis.py import the two functions

RAW_DATA_PATH = "C:\\Users\\Asus\\Documents\\medical agent\\data\\raw\\diabetes.csv" 
DB_PATH = "C:\\Users\\Asus\\Documents\\medical agent\\data\\processed\\diabetes.db"
TABLE_NAME = "diabetes"

def create_diabetes_db():
    df = load_csv(RAW_DATA_PATH)

    # Basic cleaning (ensure numeric)
    numeric_cols = df.columns
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce") # if conversion fails, it will be set to NaN.

    save_to_sqlite(df, DB_PATH, TABLE_NAME) # save the DataFrame to the SQLite database

if __name__ == "__main__":
    create_diabetes_db() # call the function to create the diabetes database
    print("[SUCCESS] diabetes.db created successfully.") 