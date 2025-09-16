import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import hashlib
import json
import os
from pathlib import Path

# Set page configuration
st.set_page_config(
    page_title="Financial Analytics Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'username' not in st.session_state:
    st.session_state.username = ""


# Load NIFTY 500 companies (sample data - you can expand this)
@st.cache_data
def load_nifty500_companies():
    """Load NIFTY 500 companies data"""
    # This is a sample subset. In production, load from CSV or API
    with open("Nifty_500.json", "r") as f:
        companies = json.load(f)
    return companies


# User authentication functions
def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()


def load_users():
    """Load users from JSON file"""
    users_file = Path("users.json")
    if users_file.exists():
        with open(users_file, 'r') as f:
            return json.load(f)
    return {}


def save_users(users):
    """Save users to JSON file"""
    with open("users.json", 'w') as f:
        json.dump(users, f)


def register_user(username, password):
    """Register a new user"""
    users = load_users()
    if username in users:
        return False, "Username already exists"

    users[username] = {
        'password': hash_password(password),
        'created_at': datetime.now().isoformat()
    }
    save_users(users)
    return True, "User registered successfully"


def authenticate_user(username, password):
    """Authenticate user credentials"""
    users = load_users()
    if username not in users:
        return False, "Username not found"

    if users[username]['password'] == hash_password(password):
        return True, "Authentication successful"
    return False, "Invalid password"


# Login/Register interface
def login_interface():
    """Display login/register interface"""
    st.title("🔐 Financial Analytics Dashboard")
    st.markdown("---")

    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:
        st.subheader("Login to Your Account")
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            login_button = st.form_submit_button("Login")

            if login_button:
                if username and password:
                    success, message = authenticate_user(username, password)
                    if success:
                        st.session_state.logged_in = True
                        st.session_state.username = username
                        st.success("Login successful!")
                        st.rerun()

                    else:
                        st.error(message)
                else:
                    st.error("Please enter both username and password")

    with tab2:
        st.subheader("Create New Account")
        with st.form("register_form"):
            new_username = st.text_input("Choose Username")
            new_password = st.text_input("Choose Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")
            register_button = st.form_submit_button("Register")

            if register_button:
                if new_username and new_password and confirm_password:
                    if new_password == confirm_password:
                        success, message = register_user(new_username, new_password)
                        if success:
                            st.success(message)
                        else:
                            st.error(message)
                    else:
                        st.error("Passwords do not match")
                else:
                    st.error("Please fill all fields")


import upstox_client
from datetime import date
import pandas as pd
import cred
import streamlit as st


@st.cache_data(ttl=300)
def fetch_stock_data(symbol: str, from_date="2024-01-01", to_date=None, unit="days", interval=1):
    """
    Fetch historical stock data from Upstox API V3.

    Args:
        symbol (str): Instrument key from Upstox (e.g., "NSE_EQ|INE002A01018" for Reliance).
        from_date (str): Start date (YYYY-MM-DD).
        to_date (str): End date (YYYY-MM-DD). Defaults to today.
        unit (str): Candle unit ("minutes", "hours", "days", "weeks", "months").
        interval (int): Interval size.
                        minutes → 1–300, hours → 1–5, days/weeks/months → 1.
    Returns:
        pd.DataFrame | None: Historical OHLCV data as DataFrame, or None if no data.
    """
    try:
        if to_date is None:
            to_date = str(date.today())

        # Configure Upstox client
        configuration = upstox_client.Configuration()
        configuration.access_token = cred.up_access_token
        api_client = upstox_client.ApiClient(configuration)

        history_api = upstox_client.HistoryV3Api(api_client)

        # Fetch data
        response = history_api.get_historical_candle_data1(
            instrument_key=symbol,
            unit=unit,
            interval=interval,
            to_date=to_date,
            from_date=from_date
        )

        if not response.data or not response.data.candles:
            st.warning(f"No data returned for {symbol}")
            return None

        # Convert to DataFrame
        df = pd.DataFrame(
            response.data.candles,
            columns=["timestamp", "open", "high", "low", "close", "volume", "open_interest"]
        )

        # Convert timestamp to datetime
        df["timestamp"] = pd.to_datetime(df["timestamp"])

        return df

    except Exception as e:
        st.error(f"Error fetching data for {symbol}: {str(e)}")
        return None


# Dashboard interface
def dashboard():
    """Main dashboard interface"""
    st.title(f"📈 Welcome, {st.session_state.username}!")

    # Sidebar for logout
    with st.sidebar:
        st.write(f"Logged in as: **{st.session_state.username}**")
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.experimental_rerun()

    # Navigation
    tabs = st.tabs(["Stock Analysis", "Technical Analysis", "Fundamental Analysis"])

    with tabs[0]:
        stock_analysis_tab()

    with tabs[1]:
        technical_analysis_tab()

    with tabs[2]:
        fundamental_analysis_tab()


def stock_analysis_tab():
    """Stock analysis tab content"""
    st.header("📊 Stock Price Analysis")

    companies = load_nifty500_companies()

    # Company selection
    col1, col2 = st.columns([2, 1])

    with col1:
        selected_company = st.selectbox(
            "Select a Company:",
            options=list(companies.keys()),
            format_func=lambda x: f"{companies[x]} ({x})"
        )

    with col2:
        chart_type = st.selectbox(
            "Chart Interval:",
            options=["Daily", "Weekly", "Monthly"]
        )

    if selected_company:
        # Fetch and display data
        with st.spinner(f"Fetching data for {companies[selected_company]}..."):
            stock_data = fetch_stock_data(selected_company)
            df = stock_data
            # Convert timestamp to datetime
            df["timestamp"] = pd.to_datetime(df["timestamp"])

            # Set timestamp as index for resampling
            df = df.set_index("timestamp")
            df["timestamp"] = pd.to_datetime(df.index)
            stock_data=df

            if stock_data is not None and not stock_data.empty:
                # Process data based on chart type
                if chart_type == "Weekly":
                    # Resample to weekly
                    weekly_data = stock_data.resample('W').agg({
                        'open': 'first',
                        'high': 'max',
                        'low': 'min',
                        'close': 'last',
                        'volume': 'sum'
                    }).dropna()
                    plot_data = weekly_data
                elif chart_type == "Monthly":
                    # Resample to monthly
                    monthly_data = stock_data.resample('M').agg({
                        'open': 'first',
                        'high': 'max',
                        'low': 'min',
                        'close': 'last',
                        'volume': 'sum'
                    }).dropna()
                    plot_data = monthly_data
                else:
                    plot_data = stock_data

                # Create candlestick chart
                fig = go.Figure(data=go.Candlestick(
                    x=plot_data['timestamp'],
                    open=plot_data['open'],
                    high=plot_data['high'],
                    low=plot_data['low'],
                    close=plot_data['close'],
                    name=selected_company
                ))

                fig.update_layout(
                    title=f"{companies[selected_company]} - {chart_type} Chart",
                    yaxis_title="Price (₹)",
                    xaxis_title="Date",
                    height=600,
                    showlegend=False
                )

                st.plotly_chart(fig, use_container_width=True)

                # Display key metrics
                latest_data = stock_data.iloc[-1]
                previous_data = stock_data.iloc[-2]

                col1, col2, col3, col4 = st.columns(4)

                with col1:
                    price_change = latest_data['Close'] - previous_data['Close']
                    price_change_pct = (price_change / previous_data['Close']) * 100
                    st.metric(
                        "Current Price",
                        f"₹{latest_data['Close']:.2f}",
                        f"{price_change:+.2f} ({price_change_pct:+.1f}%)"
                    )

                with col2:
                    st.metric("Volume", f"{latest_data['Volume']:,}")

                with col3:
                    week_high = stock_data['High'].max()
                    st.metric("6M High", f"₹{week_high:.2f}")

                with col4:
                    week_low = stock_data['Low'].min()
                    st.metric("6M Low", f"₹{week_low:.2f}")

                # Volume chart
                st.subheader("Volume Analysis")
                vol_fig = px.bar(
                    x=stock_data.index,
                    y=stock_data['Volume'],
                    title=f"{companies[selected_company]} - Trading Volume"
                )
                vol_fig.update_layout(height=300)
                st.plotly_chart(vol_fig, use_container_width=True)

                # Data table
                with st.expander("View Raw Data"):
                    st.dataframe(stock_data.tail(20))


def technical_analysis_tab():
    """Technical analysis tab content"""
    from pages.technical_analysis import show_technical_analysis
    show_technical_analysis()


def fundamental_analysis_tab():
    """Fundamental analysis tab content"""
    from pages.fundamental_analysis import show_fundamental_analysis
    show_fundamental_analysis()


# Main app logic
def main():
    """Main application logic"""
    if not st.session_state.logged_in:
        login_interface()
    else:
        dashboard()


if __name__ == "__main__":
    main()