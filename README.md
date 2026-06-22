# 📊 Web Traffic Analytics

## 🌐 Live Dashboard

🚀 **Experience the dashboard live:**  
👉 [web-traffic-analytics-fjuanadjigynagdhacprkg.streamlit.app](https://web-traffic-analytics-fjuanadjigynagdhacprkg.streamlit.app/)

---

## 🚀 Features

- **📈 Page Views** – See which pages get the most traffic.
- **⏱️ Session Duration** – Average time users spend per session.
- **🔄 Bounce Rate** – Percentage of single‑page sessions.
- **🚪 Drop‑off Analysis** – Identify where users exit the site.
- **🧭 User Journeys** – Visualize the most common paths users take.
- **📅 Date Filtering** – Slice data by any date range.
- **🎨 Beautiful Dark Theme** – Glass‑morphism design with neon accents.
- **📊 Interactive Dashboards** – Built with Streamlit and Plotly.

---

## 🛠️ Tech Stack

- **Python** – Core language.
- **Pandas** – Data manipulation and analysis.
- **Plotly & Matplotlib** – Interactive visualizations.
- **Streamlit** – Rapid dashboard development.
- **NumPy** – Numerical computations.

All libraries are open‑source and free to use.

---

## 📁 Project Structure
web_traffic_analytics/
│
├── app.py # Streamlit dashboard (main entry point)
├── main.py # CLI analysis runner
├── generate_data.py # Script to create sample CSV data
├── data_loader.py # Load and clean data
├── analytics.py # Core metrics and journey mapping
├── visualizations.py # Plotting functions (HTML exports)
├── requirements.txt # Python dependencies
├── README.md # This file
├── .gitignore # Files to exclude from version control
├── web_data.csv # Sample data (auto‑generated)
└── outputs/ # (auto‑created) Exported HTML charts

text

---

## ⚡ Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/web-traffic-analytics.git
cd web-traffic-analytics
2. Create a virtual environment (recommended)
bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
3. Install dependencies
bash
pip install -r requirements.txt
4. Generate sample data
bash
python generate_data.py
This creates web_data.csv with 50,000 rows covering January–December 2025.

5. Run the analysis (CLI)
bash
python main.py
This prints key metrics and saves HTML charts (page_views.html, drop_offs.html) in the project root.

6. Launch the interactive dashboard
bash
streamlit run app.py
Visit http://localhost:8501 in your browser.

📊 Dashboard Preview
The dashboard features:

Glass‑morphism cards with hover animations.

Dark gradient background for a modern look.

Interactive date filter – pick any range.

Bar charts for page views and drop‑offs.

Top 10 user journeys displayed as a bar chart.

Raw data viewer to inspect filtered records.

🔍 Example Insights
After analysing the sample data, you might discover:

Bounce rate > 60% – Improve landing page content or load speed.

High exit at /cart – Simplify checkout or add trust badges.

Most common journey: /home → /products → /product/1 – Ensure those pages are fast and engaging.

Low session duration on /blog – Consider adding internal links or related articles.

🚢 Deploy to the Cloud
Deploy with Streamlit Community Cloud
Push your code to a public GitHub repository.

Go to share.streamlit.io.

Sign in with GitHub and click New app.

Select your repo, branch, and set Main file path to app.py.

Click Deploy.

🧪 Customise for Your Own Data
Replace web_data.csv with your own data – ensure it has these columns:

timestamp – datetime of the page view.

user_id – unique identifier per user.

session_id – unique per session (can be generated).

page_url – the page visited.

referrer – where the user came from (optional).

The code will automatically adapt.
