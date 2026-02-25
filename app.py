import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Hyperliquid Dashboard", layout="wide")
st.title("Hyperliquid Trader Sentiment Dashboard")

# Load the data we saved in the previous cell
@st.cache_data
def load_data():
    try:
        return pd.read_csv('processed_daily_metrics.csv')
    except FileNotFoundError:
        return pd.DataFrame()

df = load_data()

if df.empty:
    st.warning("Data not found. Please run the Jupyter Notebook first to generate 'processed_daily_metrics.csv'")
else:
    # Sidebar Filters
    st.sidebar.header("Filter by Market Sentiment")
    sentiment_options = ['All'] + list(df['Sentiment_Group'].dropna().unique())
    selected_sentiment = st.sidebar.selectbox("Select Sentiment:", sentiment_options)

    if selected_sentiment != 'All':
        df = df[df['Sentiment_Group'] == selected_sentiment]

    # Top Row Metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Trading Days", int(df['Date'].nunique()))
    col2.metric("Average Win Rate", f"{df['win_rate'].mean() * 100:.1f}%")
    col3.metric("Average PnL per Day", f"${df['daily_PnL'].mean():.2f}")

    # Charts
    st.subheader(f"Daily PnL Distribution ({selected_sentiment} Days)")
    fig, ax = plt.subplots(figsize=(10, 4))
    sns.histplot(df['daily_PnL'], bins=50, kde=True, ax=ax, color='purple')
    ax.set_xlim(-5000, 5000) # Trim massive outliers for a cleaner chart
    st.pyplot(fig)
