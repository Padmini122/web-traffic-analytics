import plotly.express as px
import pandas as pd

def plot_page_views(page_views_dict):
    df = pd.DataFrame(list(page_views_dict.items()), columns=['Page', 'Views'])
    fig = px.bar(df, x='Page', y='Views', title='Page Views per Page')
    fig.write_html('page_views.html')
    return fig

def plot_drop_off_funnel(drop_offs_dict):
    pages = list(drop_offs_dict.keys())
    exits = list(drop_offs_dict.values())
    fig = px.funnel(x=exits, y=pages, title='Exit Funnel')
    fig.write_html('drop_offs.html')
    return fig

def plot_session_duration_histogram(duration_stats, session_durations_series):
    # duration_stats is a dict with 'mean', 'std', etc. We need actual series for histogram.
    # We'll pass series separately. For simplicity, we'll create a placeholder.
    # A full implementation would take the series.
    pass