from data_loader import load_and_clean_data
from analytics import calculate_metrics
from visualizations import plot_page_views, plot_drop_off_funnel

def main():
    print("Loading data...")
    df = load_and_clean_data()
    
    print("Calculating metrics...")
    metrics = calculate_metrics(df)
    
    print(f"Total sessions: {metrics['total_sessions']}")
    print(f"Bounce rate: {metrics['bounce_rate']:.2%}")
    print(f"Page views: {metrics['page_views']}")
    
    print("Generating visualizations...")
    plot_page_views(metrics['page_views'])
    plot_drop_off_funnel(metrics['drop_offs'])
    
    print("Reports saved: page_views.html, drop_offs.html")

if __name__ == "__main__":
    main()