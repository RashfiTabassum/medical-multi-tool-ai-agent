import os
from utils import load_csv, save_to_sqlite # from utilis.py import the two functions

RAW_DATA_PATH = "C:\\Users\\Asus\\Documents\\medical agent\\data\\raw\\The_Cancer_data_1500_V2.csv"
DB_PATH = "C:\\Users\\Asus\\Documents\\medical agent\\data\\processed\\cancer.db"
TABLE_NAME = "cancer_data"

def create_cancer_db(): # function to create the cancer database
    # Load CSV into DataFrame
    df = load_csv(RAW_DATA_PATH)

    # Convert yes/no or benign/malignant into 0/1 if needed
    # if "Diagnosis" in df.columns: # check if the diagnosis column exists
    df["Diagnosis"] = df["Diagnosis"].map({"M": 1, "B": 0}) # map malignant to 1 and benign to 0

    save_to_sqlite(df, DB_PATH, TABLE_NAME) # save the DataFrame to the SQLite database

if __name__ == "__main__": 
    create_cancer_db() # call the function to create the cancer database
    print("[SUCCESS] cancer.db created successfully.") 
