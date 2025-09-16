import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
from ta import add_all_ta_features
from ta.utils import dropna
import ta


def load_nifty500_companies():
    """Load NIFTY 500 companies data"""
    companies = {
        'RELIANCE.NS': 'Reliance Industries Limited',
        'TCS.NS': 'Tata Consultancy Services Limited',
        'HDFCBANK.NS': 'HDFC Bank Limited',
        'INFY.NS': 'Infosys Limited',
        'HINDUNILVR.NS': 'Hindustan Unilever Limited',
        'ICICIBANK.NS': 'ICICI Bank Limited',
        'KOTAKBANK.NS': 'Kotak Mahindra Bank Limited',
        'SBIN.NS': 'State Bank of India',
        'BHARTIARTL.NS': 'Bharti Airtel Limited',
        'ITC.NS': 'ITC Limited',
        'ASIANPAINT.NS': 'Asian Paints Limited',
        'LT.NS': 'Larsen & Toubro Limited',
        'AXISBANK.NS': 'Axis Bank Limited',
        'MARUTI.NS': 'Maruti Suzuki India Limited',
        'SUNPHARMA.NS': 'Sun Pharmaceutical Industries Limited',
        'ULTRACEMCO.NS': 'UltraTech Cement Limited',
        'TITAN.NS': 'Titan Company Limited',
        'WIPRO.NS': 'Wipro Limited',
        'NESTLEIND.NS': 'Nestle India Limited',
        'POWERGRID.NS': 'Power Grid Corporation of India Limited'
    }
    return companies


@st.cache_data(ttl=300)
def fetch_stock_data(symbol, period="6mo"):
    """Fetch stock data from Yahoo Finance"""
    try:
        stock = yf.Ticker(symbol)
        data = stock.history(period=period)
        return data
    except Exception as e:
        st.error(f"Error fetching data for {symbol}: {str(e)}")
        return None


def calculate_technical_indicators(data):
    """Calculate various technical indicators"""
    # Create a copy of data
    df = data.copy()
    df = df.reset_index()

    # Ensure column names are correct
    df.columns = ['Date', 'Open', 'High', 'Low', 'Close', 'Volume', 'Dividends', 'Stock Splits']
    df = df[['Date', 'Open', 'High', 'Low', 'Close', 'Volume']]
    df.set_index('Date', inplace=True)

    # Calculate Moving Averages
    df['MA_20'] = df['Close'].rolling(window=20).mean()
    df['MA_50'] = df['Close'].rolling(window=50).mean()
    df['MA_200'] = df['Close'].rolling(window=200).mean()

    # Calculate Exponential Moving Averages
    df['EMA_12'] = df['Close'].ewm(span=12).mean()
    df['EMA_26'] = df['Close'].ewm(span=26).mean()

    # Calculate MACD
    df['MACD'] = df['EMA_12'] - df['EMA_26']
    df['MACD_Signal'] = df['MACD'].ewm(span=9).mean()
    df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']

    # Calculate RSI
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))

    # Calculate Bollinger Bands
    bb_period = 20
    df['BB_Middle'] = df['Close'].rolling(window=bb_period).mean()
    bb_std = df['Close'].rolling(window=bb_period).std()
    df['BB_Upper'] = df['BB_Middle'] + (bb_std * 2)
    df['BB_Lower'] = df['BB_Middle'] - (bb_std * 2)

    # Calculate Stochastic Oscillator
    low_14 = df['Low'].rolling(window=14).min()
    high_14 = df['High'].rolling(window=14).max()
    df['%K'] = 100 * ((df['Close'] - low_14) / (high_14 - low_14))
    df['%D'] = df['%K'].rolling(window=3).mean()

    # Calculate Average True Range (ATR)
    high_low = df['High'] - df['Low']
    high_close = np.abs(df['High'] - df['Close'].shift())
    low_close = np.abs(df['Low'] - df['Close'].shift())
    true_range = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    df['ATR'] = true_range.rolling(window=14).mean()

    # Calculate Williams %R
    df['Williams_%R'] = -100 * ((high_14 - df['Close']) / (high_14 - low_14))

    return df


def generate_signals(data):
    """Generate buy/sell signals based on technical indicators"""
    df = data.copy()
    signals = []

    # Moving Average Crossover Signal
    if len(df) >= 50:
        if df['Close'].iloc[-1] > df['MA_20'].iloc[-1] and df['Close'].iloc[-2] <= df['MA_20'].iloc[-2]:
            signals.append(("Moving Average", "BUY", "Price crossed above 20-day MA"))
        elif df['Close'].iloc[-1] < df['MA_20'].iloc[-1] and df['Close'].iloc[-2] >= df['MA_20'].iloc[-2]:
            signals.append(("Moving Average", "SELL", "Price crossed below 20-day MA"))

    # RSI Signals
    latest_rsi = df['RSI'].iloc[-1]
    if latest_rsi < 30:
        signals.append(("RSI", "BUY", f"RSI oversold at {latest_rsi:.1f}"))
    elif latest_rsi > 70:
        signals.append(("RSI", "SELL", f"RSI overbought at {latest_rsi:.1f}"))

    # MACD Signal
    if len(df) >= 2:
        if df['MACD'].iloc[-1] > df['MACD_Signal'].iloc[-1] and df['MACD'].iloc[-2] <= df['MACD_Signal'].iloc[-2]:
            signals.append(("MACD", "BUY", "MACD crossed above signal line"))
        elif df['MACD'].iloc[-1] < df['MACD_Signal'].iloc[-1] and df['MACD'].iloc[-2] >= df['MACD_Signal'].iloc[-2]:
            signals.append(("MACD", "SELL", "MACD crossed below signal line"))

    # Bollinger Bands
    latest_close = df['Close'].iloc[-1]
    latest_bb_upper = df['BB_Upper'].iloc[-1]
    latest_bb_lower = df['BB_Lower'].iloc[-1]

    if latest_close <= latest_bb_lower:
        signals.append(("Bollinger Bands", "BUY", "Price at lower band"))
    elif latest_close >= latest_bb_upper:
        signals.append(("Bollinger Bands", "SELL", "Price at upper band"))

    return signals


def show_technical_analysis():
    """Show technical analysis interface"""
    st.header("📈 Technical Analysis")
    st.markdown("Advanced technical indicators and trading signals")

    companies = load_nifty500_companies()

    # Company selection
    col1, col2 = st.columns([2, 1])

    with col1:
        selected_company = st.selectbox(
            "Select Company for Technical Analysis:",
            options=list(companies.keys()),
            format_func=lambda x: f"{companies[x]} ({x})",
            key="tech_company_select"
        )

    with col2:
        analysis_type = st.selectbox(
            "Analysis Type:",
            ["Overview", "Moving Averages", "Oscillators", "Bollinger Bands", "Volume Analysis"]
        )

    if selected_company:
        with st.spinner(f"Loading technical analysis for {companies[selected_company]}..."):
            stock_data = fetch_stock_data(selected_company)

            if stock_data is not None and not stock_data.empty:
                # Calculate technical indicators
                tech_data = calculate_technical_indicators(stock_data)

                if analysis_type == "Overview":
                    show_overview_analysis(tech_data, companies[selected_company])
                elif analysis_type == "Moving Averages":
                    show_moving_averages_analysis(tech_data, companies[selected_company])
                elif analysis_type == "Oscillators":
                    show_oscillators_analysis(tech_data, companies[selected_company])
                elif analysis_type == "Bollinger Bands":
                    show_bollinger_bands_analysis(tech_data, companies[selected_company])
                elif analysis_type == "Volume Analysis":
                    show_volume_analysis(tech_data, companies[selected_company])


def show_overview_analysis(data, company_name):
    """Show overview technical analysis"""
    st.subheader(f"Technical Overview - {company_name}")

    # Generate signals
    signals = generate_signals(data)

    # Display current metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        current_price = data['Close'].iloc[-1]
        st.metric("Current Price", f"₹{current_price:.2f}")

    with col2:
        current_rsi = data['RSI'].iloc[-1]
        rsi_color = "normal"
        if current_rsi > 70:
            rsi_color = "red"
        elif current_rsi < 30:
            rsi_color = "green"
        st.metric("RSI", f"{current_rsi:.1f}")

    with col3:
        current_macd = data['MACD'].iloc[-1]
        st.metric("MACD", f"{current_macd:.3f}")

    with col4:
        current_atr = data['ATR'].iloc[-1]
        st.metric("ATR", f"{current_atr:.2f}")

    # Trading Signals
    st.subheader("📊 Trading Signals")
    if signals:
        for indicator, signal_type, description in signals:
            if signal_type == "BUY":
                st.success(f"🔵 **{indicator}**: {signal_type} - {description}")
            else:
                st.error(f"🔴 **{indicator}**: {signal_type} - {description}")
    else:
        st.info("No strong signals detected at the moment.")

    # Price with key levels
    fig = go.Figure()

    # Add candlestick
    fig.add_trace(go.Candlestick(
        x=data.index,
        open=data['Open'],
        high=data['High'],
        low=data['Low'],
        close=data['Close'],
        name="Price"
    ))

    # Add moving averages
    fig.add_trace(go.Scatter(x=data.index, y=data['MA_20'], name="MA 20", line=dict(color='orange')))
    fig.add_trace(go.Scatter(x=data.index, y=data['MA_50'], name="MA 50", line=dict(color='blue')))

    fig.update_layout(
        title=f"{company_name} - Price Action with Moving Averages",
        yaxis_title="Price (₹)",
        height=600
    )

    st.plotly_chart(fig, use_container_width=True)


def show_moving_averages_analysis(data, company_name):
    """Show moving averages analysis"""
    st.subheader(f"Moving Averages Analysis - {company_name}")

    # Price with multiple MAs
    fig = go.Figure()

    fig.add_trace(go.Scatter(x=data.index, y=data['Close'], name="Close Price", line=dict(color='black')))
    fig.add_trace(go.Scatter(x=data.index, y=data['MA_20'], name="MA 20", line=dict(color='orange')))
    fig.add_trace(go.Scatter(x=data.index, y=data['MA_50'], name="MA 50", line=dict(color='blue')))
    if 'MA_200' in data.columns:
        fig.add_trace(go.Scatter(x=data.index, y=data['MA_200'], name="MA 200", line=dict(color='red')))

    fig.update_layout(
        title=f"{company_name} - Moving Averages",
        yaxis_title="Price (₹)",
        height=500
    )

    st.plotly_chart(fig, use_container_width=True)

    # Current MA positions
    col1, col2, col3 = st.columns(3)

    with col1:
        ma20 = data['MA_20'].iloc[-1]
        current = data['Close'].iloc[-1]
        pct_from_ma20 = ((current - ma20) / ma20) * 100
        st.metric("Distance from MA20", f"{pct_from_ma20:+.1f}%")

    with col2:
        ma50 = data['MA_50'].iloc[-1]
        pct_from_ma50 = ((current - ma50) / ma50) * 100
        st.metric("Distance from MA50", f"{pct_from_ma50:+.1f}%")

    with col3:
        if 'MA_200' in data.columns and not pd.isna(data['MA_200'].iloc[-1]):
            ma200 = data['MA_200'].iloc[-1]
            pct_from_ma200 = ((current - ma200) / ma200) * 100
            st.metric("Distance from MA200", f"{pct_from_ma200:+.1f}%")


def show_oscillators_analysis(data, company_name):
    """Show oscillators analysis"""
    st.subheader(f"Oscillators Analysis - {company_name}")

    # RSI Chart
    fig_rsi = go.Figure()
    fig_rsi.add_trace(go.Scatter(x=data.index, y=data['RSI'], name="RSI", line=dict(color='purple')))
    fig_rsi.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="Overbought")
    fig_rsi.add_hline(y=30, line_dash="dash", line_color="green", annotation_text="Oversold")
    fig_rsi.add_hline(y=50, line_dash="dash", line_color="gray", annotation_text="Neutral")

    fig_rsi.update_layout(
        title="RSI (Relative Strength Index)",
        yaxis_title="RSI",
        height=300
    )

    st.plotly_chart(fig_rsi, use_container_width=True)

    # MACD Chart
    fig_macd = go.Figure()
    fig_macd.add_trace(go.Scatter(x=data.index, y=data['MACD'], name="MACD", line=dict(color='blue')))
    fig_macd.add_trace(go.Scatter(x=data.index, y=data['MACD_Signal'], name="Signal Line", line=dict(color='red')))
    fig_macd.add_trace(go.Bar(x=data.index, y=data['MACD_Histogram'], name="Histogram", marker_color='gray'))

    fig_macd.update_layout(
        title="MACD (Moving Average Convergence Divergence)",
        yaxis_title="MACD",
        height=300
    )

    st.plotly_chart(fig_macd, use_container_width=True)

    # Stochastic Oscillator
    fig_stoch = go.Figure()
    fig_stoch.add_trace(go.Scatter(x=data.index, y=data['%K'], name="%K", line=dict(color='blue')))
    fig_stoch.add_trace(go.Scatter(x=data.index, y=data['%D'], name="%D", line=dict(color='red')))
    fig_stoch.add_hline(y=80, line_dash="dash", line_color="red", annotation_text="Overbought")
    fig_stoch.add_hline(y=20, line_dash="dash", line_color="green", annotation_text="Oversold")

    fig_stoch.update_layout(
        title="Stochastic Oscillator",
        yaxis_title="Stochastic %",
        height=300
    )

    st.plotly_chart(fig_stoch, use_container_width=True)


def show_bollinger_bands_analysis(data, company_name):
    """Show Bollinger Bands analysis"""
    st.subheader(f"Bollinger Bands Analysis - {company_name}")

    fig = go.Figure()

    # Add candlestick
    fig.add_trace(go.Candlestick(
        x=data.index,
        open=data['Open'],
        high=data['High'],
        low=data['Low'],
        close=data['Close'],
        name="Price"
    ))

    # Add Bollinger Bands
    fig.add_trace(go.Scatter(x=data.index, y=data['BB_Upper'], name="Upper Band", line=dict(color='red')))
    fig.add_trace(go.Scatter(x=data.index, y=data['BB_Middle'], name="Middle Band (SMA)", line=dict(color='orange')))
    fig.add_trace(go.Scatter(x=data.index, y=data['BB_Lower'], name="Lower Band", line=dict(color='green')))

    # Fill between bands
    fig.add_trace(go.Scatter(
        x=list(data.index) + list(data.index[::-1]),
        y=list(data['BB_Upper']) + list(data['BB_Lower'][::-1]),
        fill='toself',
        fillcolor='rgba(0,100,80,0.2)',
        line=dict(color='rgba(255,255,255,0)'),
        hoverinfo="skip",
        showlegend=False,
        name="BB Range"
    ))

    fig.update_layout(
        title=f"{company_name} - Bollinger Bands",
        yaxis_title="Price (₹)",
        height=600
    )

    st.plotly_chart(fig, use_container_width=True)

    # BB Statistics
    current_price = data['Close'].iloc[-1]
    bb_upper = data['BB_Upper'].iloc[-1]
    bb_lower = data['BB_Lower'].iloc[-1]
    bb_width = bb_upper - bb_lower
    bb_position = (current_price - bb_lower) / bb_width

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("BB Width", f"₹{bb_width:.2f}")

    with col2:
        st.metric("BB Position", f"{bb_position:.1%}")

    with col3:
        if bb_position > 0.8:
            st.error("Near Upper Band")
        elif bb_position < 0.2:
            st.success("Near Lower Band")
        else:
            st.info("Within Bands")


def show_volume_analysis(data, company_name):
    """Show volume analysis"""
    st.subheader(f"Volume Analysis - {company_name}")

    # Calculate volume indicators
    data['Volume_MA'] = data['Volume'].rolling(window=20).mean()
    data['Volume_Ratio'] = data['Volume'] / data['Volume_MA']

    # Price and Volume Chart
    fig = go.Figure()

    # Add secondary y-axis for volume
    fig.add_trace(go.Candlestick(
        x=data.index,
        open=data['Open'],
        high=data['High'],
        low=data['Low'],
        close=data['Close'],
        name="Price"
    ))

    fig.update_layout(
        title=f"{company_name} - Price Action",
        yaxis_title="Price (₹)",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

    # Volume Chart
    fig_vol = go.Figure()

    # Color bars based on price movement
    colors = ['green' if close >= open else 'red'
              for close, open in zip(data['Close'], data['Open'])]

    fig_vol.add_trace(go.Bar(
        x=data.index,
        y=data['Volume'],
        name="Volume",
        marker_color=colors
    ))

    fig_vol.add_trace(go.Scatter(
        x=data.index,
        y=data['Volume_MA'],
        name="Volume MA(20)",
        line=dict(color='orange')
    ))

    fig_vol.update_layout(
        title="Volume Analysis",
        yaxis_title="Volume",
        height=300
    )

    st.plotly_chart(fig_vol, use_container_width=True)

    # Volume metrics
    col1, col2, col3 = st.columns(3)

    with col1:
        avg_volume = data['Volume'].mean()
        st.metric("Average Volume", f"{avg_volume:,.0f}")

    with col2:
        current_volume = data['Volume'].iloc[-1]
        volume_change = ((current_volume - avg_volume) / avg_volume) * 100
        st.metric("Latest Volume", f"{current_volume:,.0f}", f"{volume_change:+.1f}%")

    with col3:
        high_volume_days = (data['Volume_Ratio'] > 1.5).sum()
        st.metric("High Volume Days", f"{high_volume_days}")

    # Volume analysis insights
    st.subheader("Volume Insights")
    latest_ratio = data['Volume_Ratio'].iloc[-1]

    if latest_ratio > 2:
        st.warning("⚠️ **Exceptionally High Volume** - Significant market interest")
    elif latest_ratio > 1.5:
        st.info("📈 **Above Average Volume** - Increased activity")
    elif latest_ratio < 0.5:
        st.info("📉 **Below Average Volume** - Lower market interest")
    else:
        st.success("✅ **Normal Volume** - Typical trading activity")