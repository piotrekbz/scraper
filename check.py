import sqlite3
import pandas as pd

conn = sqlite3.connect('jobs.db')
df = pd.read_sql("SELECT * FROM jobs", conn)
print(df)
conn.close()