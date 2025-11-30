import pandas as pd
import sqlite3
import os

def load_csv(csv_path: str) -> pd.DataFrame: # it's a function that loads a CSV file into a pandas DataFrame
    if not os.path.exists(csv_path): 
        raise FileNotFoundError(f"CSV not found: {csv_path}")
    
    df = pd.read_csv(csv_path) 
    print(f"[INFO] Loaded CSV: {csv_path} with shape {df.shape}") # logs the shape of the DataFrame
    return df 


def save_to_sqlite(df: pd.DataFrame, db_path: str, table_name: str): # function that saves a DataFrame to a SQLite database
    """
    Saves a pandas DataFrame into a SQLite database.
    Creates the DB file if it doesn't exist.
    """
    conn = sqlite3.connect(db_path) # connect to the SQLite database. what sqlite database does it connect to? the one specified by db_path
    df.to_sql(table_name, conn, if_exists="replace", index=False) # saves the DataFrame to the specified table in the database, replacing it if it already exists
    conn.close() # closes the database connection

    print(f"[INFO] Saved table '{table_name}' to {db_path}") # logs the action of saving the table to the database
