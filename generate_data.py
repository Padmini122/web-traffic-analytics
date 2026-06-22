import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Define page URLs and referrers
pages = ['/home', '/products', '/product/1', '/cart', '/checkout', '/about', '/blog']
referrers = ['google', 'facebook', 'twitter', 'direct', 'bing']

# Generate random timestamps over 365 days (full year)
start_date = datetime(2025, 1, 1)
end_date = start_date + timedelta(days=364)  # Dec 31, 2025
total_days = 365

# Increase rows for a full year (e.g., 50,000 rows ~ 137 hits/day)
num_rows = 50000
timestamps = [start_date + timedelta(seconds=random.randint(0, total_days*24*3600)) 
              for _ in range(num_rows)]
timestamps.sort()

# Assign users (e.g., 500 unique users)
user_ids = [random.randint(1, 500) for _ in range(num_rows)]

# Assign page and referrer
page_urls = [random.choice(pages) for _ in range(num_rows)]
referrers_list = [random.choice(referrers) for _ in range(num_rows)]

# Build session IDs (30 min timeout)
df = pd.DataFrame({'timestamp': timestamps, 'user_id': user_ids, 
                   'page_url': page_urls, 'referrer': referrers_list})
df = df.sort_values(['user_id', 'timestamp'])
df['prev_time'] = df.groupby('user_id')['timestamp'].shift(1)
df['session_id'] = ((df['timestamp'] - df['prev_time']) > timedelta(minutes=30)).cumsum()
df['session_id'] = df['user_id'].astype(str) + '_' + df['session_id'].astype(str)

# Save to CSV
df[['timestamp', 'user_id', 'session_id', 'page_url', 'referrer']].to_csv('web_data.csv', index=False)
print(f"Sample data generated: web_data.csv ({start_date.date()} to {end_date.date()}, {num_rows} rows)")