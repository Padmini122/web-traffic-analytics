import pandas as pd

def calculate_metrics(df):
    # Session duration (seconds)
    session_duration = df.groupby('session_id')['timestamp'].agg(lambda x: (x.max() - x.min()).total_seconds())
    
    # Bounce sessions (duration 0 means single page)
    bounce_sessions = session_duration[session_duration == 0].count()
    total_sessions = len(session_duration)
    bounce_rate = bounce_sessions / total_sessions if total_sessions > 0 else 0
    
    # Page views per page
    page_views = df['page_url'].value_counts().to_dict()
    
    # Drop-offs: last page of each session
    last_pages = df.sort_values('timestamp').groupby('session_id').last()['page_url']
    drop_offs = last_pages.value_counts().to_dict()
    
    # User journeys: list of page sequences
    journeys = df.sort_values('timestamp').groupby('session_id')['page_url'].agg(list).to_dict()
    
    return {
        'total_sessions': total_sessions,
        'bounce_rate': bounce_rate,
        'page_views': page_views,
        'drop_offs': drop_offs,
        'journeys': journeys,
        'session_duration': session_duration.describe().to_dict()
    }