import pandas as pd
import pymysql

# Load CSV
df = pd.read_csv('NASDAQ_SPY_data.csv')

# Create MySQL connection
connect_database = pymysql.connect(
    host='localhost',
    user='root',
    password='your_saved_password',
    database='spy_database'
)

# Convert df to SQL table
df.to_sql('spy_data', connect_database, if_exists='replace', index=False)

connect_database.close()

print("CSV successfully converted to MySQL!")
