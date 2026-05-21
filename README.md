# 🎵 Spotify User Growth & Engagement Analysis
This is a data science project exploring my personal listening behavior as a basis for how to maintaining user retention and maximize growth analytics.

## Project Overview

This project uses the Spotify Web API to analyze personal listening data and identify what drives user engagement and retention. The core question: **what makes a user stay?** by looking at my own user data!

By modeling my own listening patterns, this project simulates how companies including Spotify can cater their marketing and performance teams to retain users. This can also help guide budget allocation and media strategies! 

**Status: 🚧 In Progress**

---

## Business Context

Spotify's growth team faces a core challenge: understanding which users are at risk of leaving, what content keeps them engaged, and how marketing spend can be optimized to convert free users to premium subscribers.

This project approaches that problem from the bottom up by using real personal listening data to:
- Identify audio features that predict high engagement
- Model "skip vs. stay" behavior as a proxy for retention
- Simulate A/B testing frameworks for marketing experiments
- Build a dashboard that translates user-level insights into growth strategy recommendations

---

## Technical Stack

| Tool | Purpose |
|---|---|
| Python | Core analysis and modeling |
| Spotipy | Spotify Web API wrapper |
| pandas / NumPy | Data wrangling |
| scikit-learn | ML modeling (Random Forest, Logistic Regression) |
| Matplotlib / Seaborn | Exploratory visualizations |
| Streamlit | Interactive dashboard |

---

## Project Structure

```
spotify-growth-analysis/
│
├── fetch_data.py          # Pull listening data from Spotify API
├── eda.py                 # Exploratory data analysis
├── model.py               # Engagement prediction model
├── dashboard.py           # Streamlit dashboard
├── requirements.txt       # Dependencies
├── .env.example           # Template for API credentials (keys not included)
├── .gitignore
└── README.md
```

---

## Methodology

### 1. Data Collection
- Top 50 tracks (short, medium, long term) via Spotify API
- Recently played tracks
- Audio features: tempo, energy, danceability, valence, acousticness, speechiness, loudness

### 2. Exploratory Analysis
- Distribution of audio features across engagement tiers
- Correlation analysis between features and popularity score
- Temporal listening patterns (time of day, day of week)

### 3. Engagement Modeling
- Define engagement proxy: tracks in top 50 = high engagement, recently played once = low engagement
- Feature engineering on audio characteristics
- Random Forest classifier to predict engagement tier
- Model evaluation: accuracy, precision, recall, ROC-AUC

### 4. Growth Analytics Simulation
- Simulate A/B test: "marketing campaign" targeting high-engagement audio profiles vs. random
- Model incremental lift from targeted vs. untargeted outreach
- Dashboard showing efficiency metrics: CPM proxy, conversion rate proxy

---

## Key Questions This Project Answers

1. What audio features are most predictive of whether I keep listening to a song?
2. How does my engagement behavior vary across time periods?
3. If Spotify ran a targeted campaign based on my listening profile, how much more efficient would it be vs. untargeted?
4. What does a scalable dashboard for tracking user-level engagement look like?

---

## Results
*Coming soon — model training and dashboard in progress*

---

## How to Run

1. Clone the repo
2. Create a `.env` file using `.env.example` as a template
3. Add your own Spotify API credentials from [developer.spotify.com](https://developer.spotify.com/dashboard)
4. Install dependencies:
```bash
pip install -r requirements.txt
```
5. Fetch your data:
```bash
python fetch_data.py
```
6. Launch the dashboard:
```bash
streamlit run dashboard.py
```

---

## About

Built by **Priyanshi Singh** — UC Davis senior, Data Science + Computational Cognitive Science.  
Inspired by Spotify's Business Analytics team and their work on growth, retention, and performance marketing at scale.

[LinkedIn](https://linkedin.com/in/priyanshisinghh) | [GitHub](https://github.com/priyanshisinghh)