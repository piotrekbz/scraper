import sqlite3
import pandas as pd 
from datetime import datetime

def save(jobs):
    df = pd.DataFrame(jobs)
    df['scraped_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    conn = sqlite3.connect('jobs.db')
    df.to_sql('jobs' , conn , if_exists='append' , index = False)
    conn.close()