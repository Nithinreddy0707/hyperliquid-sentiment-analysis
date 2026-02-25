# Hyperliquid Trader Behavior & Market Sentiment Analysis

## Methodology & Insights
1. **The Revenge Trading Effect:** On "Fear" days, trade frequency violently spikes to ~1,793 trades/day driven by "Inconsistent Traders" panic-selling.
2. **The Fat Tail Distribution:** During Fear days, median PnL is negative (-$3.85). The majority of retail traders lose money, while a small fraction of large-size traders absorb the panic for massive gains.
3. **Momentum Chasing:** Average position sizes more than double during Fear days as traders chase downward momentum.

## Actionable Strategy Recommendations
* **Strategy 1 (Circuit Breaker):** During "Fear" days, enforce a hard daily trade limit for the "Inconsistent" segment to prevent overtrading.
* **Strategy 2 (Fat-Tail Sizing):** During "Fear" days, drastically reduce maximum allowable position sizes for retail accounts to survive volatility.

## Setup & Bonus Implementations
This project includes a K-Means clustering model, a predictive Random Forest Machine Learning model, and an interactive Streamlit dashboard. 

**To run the dashboard:**
1. `pip install -r requirements.txt`
2. `streamlit run app.py`
