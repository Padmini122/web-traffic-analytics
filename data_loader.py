import pandas as pd

def load_and_clean_data(filepath='web_data.csv'):
    df = pd.read_csv(filepath, parse_dates=['timestamp'])
    
    # Remove duplicates
    df = df.drop_duplicates(subset=['user_id', 'timestamp'])
    
    # Drop rows with missing essential fields
    df = df.dropna(subset=['page_url', 'user_id', 'session_id'])
    
    # Create date column
    df['date'] = df['timestamp'].dt.date
    
    return df

if __name__ == "__main__":
    df = load_and_clean_data()
    print(df.head())
    print(f"Loaded {len(df)} clean rows")