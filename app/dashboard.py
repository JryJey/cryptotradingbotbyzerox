#!/usr/bin/env python3
"""
Interactive 3D Dashboard untuk Crypto Trading Bot
Built with Streamlit + Plotly
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import logging
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from data.database import Database
from config.settings import *

# Configure logging
logging.basicConfig(level=LOG_LEVEL)
logger = logging.getLogger(__name__)

# Configure Streamlit
st.set_page_config(
    page_title="Crypto Trading Bot Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS untuk immersive experience
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #0f0f1e 0%, #16213e 100%);
        color: #e0e0e0;
    }
    .metric-card {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        border-left: 4px solid #00d4ff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 0 20px rgba(0, 212, 255, 0.1);
    }
    .profit {
        color: #00ff00;
    }
    .loss {
        color: #ff0000;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'db' not in st.session_state:
    st.session_state.db = Database(DB_PATH)


def create_3d_portfolio_chart():
    """Create 3D portfolio visualization"""
    # Sample data
    trades = st.session_state.db.get_trades(limit=50)
    
    if not trades:
        st.info("No trades yet")
        return
    
    df = pd.DataFrame(trades)
    
    # Create 3D scatter plot
    fig = go.Figure(data=[go.Scatter3d(
        x=df['timestamp'] if 'timestamp' in df.columns else range(len(df)),
        y=df['quantity'] if 'quantity' in df.columns else [1]*len(df),
        z=df['price'] if 'price' in df.columns else [1]*len(df),
        mode='markers',
        marker=dict(
            size=5,
            color=df['side'].apply(lambda x: 'green' if x == 'BUY' else 'red') if 'side' in df.columns else 'blue',
            opacity=0.8
        )
    )])
    
    fig.update_layout(
        title="3D Portfolio Overview",
        scene=dict(
            xaxis_title="Time",
            yaxis_title="Quantity",
            zaxis_title="Price",
            bgcolor="rgba(15, 15, 30, 0.9)",
            gridcolor="rgba(100, 100, 100, 0.2)",
        ),
        paper_bgcolor="rgba(15, 15, 30, 0.9)",
        font=dict(color="#e0e0e0")
    )
    
    st.plotly_chart(fig, use_container_width=True)


def create_performance_heatmap():
    """Create performance heatmap"""
    # Sample correlation matrix
    pairs = ['BTC', 'ETH', 'BNB', 'XRP', 'ADA']
    data = [
        [1.0, 0.85, 0.72, 0.45, 0.38],
        [0.85, 1.0, 0.68, 0.42, 0.35],
        [0.72, 0.68, 1.0, 0.55, 0.48],
        [0.45, 0.42, 0.55, 1.0, 0.62],
        [0.38, 0.35, 0.48, 0.62, 1.0]
    ]
    
    fig = go.Figure(data=go.Heatmap(
        z=data,
        x=pairs,
        y=pairs,
        colorscale='Viridis',
        showscale=True
    ))
    
    fig.update_layout(
        title="Asset Correlation Matrix",
        paper_bgcolor="rgba(15, 15, 30, 0.9)",
        font=dict(color="#e0e0e0")
    )
    
    st.plotly_chart(fig, use_container_width=True)


def main():
    """Main dashboard"""
    
    # Header dengan gradient
    st.markdown("""
    # 🚀 Crypto Trading Bot Dashboard by ZeroX
    ### Real-time Trading Analytics & Portfolio Management
    """)
    
    st.divider()
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")
        
        selected_exchange = st.selectbox(
            "Select Exchange",
            ["Binance", "Bybit"]
        )
        
        refresh_rate = st.slider(
            "Refresh Rate (seconds)",
            min_value=5,
            max_value=60,
            value=30
        )
        
        st.divider()
        
        trading_enabled = st.toggle("🤖 Enable Trading", value=False)
        
        if trading_enabled:
            st.warning("⚠️ Trading is ENABLED - Use with caution!")
        
        st.divider()
        st.markdown("### 📊 Quick Stats")
        st.metric("Total Trades", "42")
        st.metric("Win Rate", "62.5%")
        st.metric("ROI", "+18.5%")
    
    # Main content
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "💰 Total Balance",
            "$10,250.50",
            "+$250.50"
        )
    
    with col2:
        st.metric(
            "📈 PnL",
            "$2,500.00",
            "+24.4%"
        )
    
    with col3:
        st.metric(
            "🎯 Active Positions",
            "5",
            "-1"
        )
    
    with col4:
        st.metric(
            "⚡ Win Rate",
            "62.5%",
            "+5.2%"
        )
    
    st.divider()
    
    # Tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Portfolio",
        "📈 Price Charts",
        "💹 Trade History",
        "🎯 Active Orders",
        "📉 Analytics"
    ])
    
    with tab1:
        st.subheader("3D Portfolio Overview")
        create_3d_portfolio_chart()
        
        st.subheader("Performance Heatmap")
        create_performance_heatmap()
    
    with tab2:
        st.subheader("Price Charts")
        pair = st.selectbox("Select Pair", ["BTC/USDT", "ETH/USDT", "BNB/USDT"])
        timeframe = st.selectbox("Timeframe", ["1h", "4h", "1d", "1w"])
        
        # Sample candlestick chart
        fig = go.Figure(data=[go.Candlestick(
            x=pd.date_range(start='2024-01-01', periods=100, freq='H'),
            open=[100 + i for i in range(100)],
            high=[102 + i for i in range(100)],
            low=[98 + i for i in range(100)],
            close=[101 + i for i in range(100)]
        )])
        
        fig.update_layout(
            title=f"{pair} - {timeframe}",
            paper_bgcolor="rgba(15, 15, 30, 0.9)",
            font=dict(color="#e0e0e0")
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.subheader("Trade History")
        
        trades = st.session_state.db.get_trades(limit=20)
        
        if trades:
            df = pd.DataFrame(trades)
            st.dataframe(
                df[['id', 'pair', 'side', 'quantity', 'price', 'status', 'created_at']],
                use_container_width=True
            )
        else:
            st.info("No trades yet")
    
    with tab4:
        st.subheader("Active Orders")
        st.info("No active orders at the moment")
    
    with tab5:
        st.subheader("Analytics & Metrics")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Sharpe Ratio", "1.85", "High")
            st.metric("Max Drawdown", "-8.5%", "Moderate")
        
        with col2:
            st.metric("Sortino Ratio", "2.45", "Very High")
            st.metric("Win Trades", "21/33", "63.6%")


if __name__ == "__main__":
    main()
