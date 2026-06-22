# Web Traffic Analytics

## Setup
1. Clone/download the project.
2. Create virtual environment: `python -m venv venv`
3. Activate: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
4. Install dependencies: `pip install -r requirements.txt`
5. Generate sample data: `python generate_data.py`
6. Run analysis: `python main.py`
7. Launch dashboard: `streamlit run app.py`

## Example Insights
- **Bounce rate** > 60%? Improve landing page content.
- **High drop-off at /cart**? Simplify checkout.
- **Most common journey**: /home → /products → /product/1. Ensure those pages load fast.

## Files
- `generate_data.py`: Creates sample CSV.
- `data_loader.py`: Cleans and loads data.
- `analytics.py`: Calculates metrics.
- `visualizations.py`: Creates plots.
- `main.py`: CLI entry point.
- `app.py`: Streamlit dashboard.