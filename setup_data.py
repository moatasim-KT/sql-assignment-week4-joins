import mysql.connector
import pandas as pd
import os

DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "user": os.environ.get("DB_USER", "root"),
    "password": os.environ.get("DB_PASSWORD", "rootpassword"),
    "database": os.environ.get("DB_NAME", "employees_db")
}

def load_data():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    
    files_to_tables = {
        'customers.csv': 'customers',
        'orders.csv': 'orders'
    }

    data_dir = os.path.join(os.getcwd(), 'data')
    
    for filename, table in files_to_tables.items():
        filepath = os.path.join(data_dir, filename)
        if os.path.exists(filepath):
            print(f"Loading {filename} into {table}...")
            df = pd.read_csv(filepath)
            for _, row in df.iterrows():
                columns = ", ".join(row.index)
                placeholders = ", ".join(["%s"] * len(row))
                sql = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
                cursor.execute(sql, tuple(row))
    
    conn.commit()
    cursor.close()
    conn.close()
    print("Data loaded for Week 4.")

if __name__ == "__main__":
    load_data()
