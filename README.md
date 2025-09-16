# Financial Analytics Dashboard 📈

A comprehensive Streamlit-based financial analytics application for analyzing NIFTY 500 companies with authentication, stock data visualization, technical analysis, and fundamental analysis.

## Features

### 🔐 User Authentication
- Secure login/registration system
- Session management
- User data persistence

### 📊 Stock Analysis Dashboard
- Real-time stock data from Yahoo Finance
- Interactive candlestick charts
- Multiple timeframe analysis (Daily, Weekly, Monthly)
- Key performance metrics
- Volume analysis
- 6-month historical data

### 📈 Technical Analysis
- **Moving Averages**: SMA 20, 50, 200 and EMA 12, 26
- **MACD**: Moving Average Convergence Divergence with signal line
- **RSI**: Relative Strength Index with overbought/oversold levels
- **Bollinger Bands**: Price volatility and trend analysis
- **Stochastic Oscillator**: Momentum indicator
- **Volume Analysis**: Trading volume patterns
- **ATR**: Average True Range for volatility measurement
- **Williams %R**: Momentum oscillator
- **Trading Signals**: Automated buy/sell signal generation

### 📊 Fundamental Analysis
- **Company Overview**: Basic information, business summary, key metrics
- **Financial Ratios**: Valuation, profitability, growth, and health ratios
- **Financial Statements**: Income statement, balance sheet, cash flow
- **Peer Comparison**: Compare with sector peers
- **Valuation Assessment**: Automated valuation analysis

## Installation

1. **Clone the repository:**
```bash
git clone https://github.com/your-username/financial-analytics-dashboard.git
cd financial-analytics-dashboard
```

2. **Create a virtual environment:**
```bash
python -m venv financial_env
source financial_env/bin/activate  # On Windows: financial_env\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Usage

1. **Run the application:**
```bash
streamlit run app.py
```

2. **Access the dashboard:**
   - Open your browser and go to `http://localhost:8501`
   - Register a new account or login with existing credentials
   - Start analyzing stocks!

## Project Structure

```
financial-analytics-dashboard/
│
├── app.py                          # Main Streamlit application
├── pages/
│   ├── __init__.py                 # Package initialization
│   ├── technical_analysis.py       # Technical analysis module
│   └── fundamental_analysis.py     # Fundamental analysis module
├── requirements.txt                # Python dependencies
├── users.json                      # User authentication data (auto-generated)
└── README.md                       # Project documentation
```

## Supported Companies

The application supports analysis of NIFTY 500 companies. Current sample includes:
- Reliance Industries Limited (RELIANCE.NS)
- Tata Consultancy Services (TCS.NS)
- HDFC Bank (HDFCBANK.NS)
- Infosys (INFY.NS)
- And many more...

## Technical Indicators Explained

### Moving Averages
- **SMA 20/50/200**: Simple moving averages for trend identification
- **EMA 12/26**: Exponential moving averages for MACD calculation

### Oscillators
- **RSI**: Values above 70 indicate overbought, below 30 indicate oversold
- **MACD**: Trend-following momentum indicator
- **Stochastic %K/%D**: Compares closing price to price range over time
- **Williams %R**: Momentum indicator measuring overbought/oversold levels

### Volume Indicators
- **Volume Analysis**: Identifies unusual trading activity
- **Volume Moving Average**: 20-period average for comparison

### Volatility Indicators
- **Bollinger Bands**: Price volatility bands around moving average
- **ATR**: Measures market volatility

## Data Sources

- **Stock Data**: Yahoo Finance API via yfinance library
- **Real-time Prices**: Updated every 5 minutes (cached)
- **Financial Statements**: Annual data from Yahoo Finance
- **Company Information**: Comprehensive company details and ratios

## Features in Detail

### Authentication System
- SHA-256 password hashing
- JSON-based user storage
- Session state management
- Secure login/logout functionality

### Stock Analysis
- Interactive Plotly charts
- Multiple timeframe support
- Real-time price updates
- Volume pattern analysis
- Key metric calculations

### Technical Analysis
- 15+ technical indicators
- Automated signal generation
- Multiple chart types
- Customizable timeframes
- Professional-grade analysis tools

### Fundamental Analysis
- Financial ratio calculations
- Peer comparison analysis
- Financial statement visualization
- Valuation assessments
- Company overview and metrics

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## Future Enhancements

- [ ] Portfolio tracking and management
- [ ] Options chain analysis
- [ ] Sector-wise analysis
- [ ] Economic calendar integration
- [ ] News sentiment analysis
- [ ] Real-time alerts and notifications
- [ ] Export functionality for reports
- [ ] Mobile-responsive design
- [ ] Database integration
- [ ] Advanced charting tools

## Dependencies

- **Streamlit**: Web application framework
- **yfinance**: Yahoo Finance data retrieval
- **Plotly**: Interactive charts and visualizations
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **TA**: Technical analysis library
- **Python-dateutil**: Date manipulation utilities

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Disclaimer

This application is for educational and informational purposes only. It does not constitute financial advice. Always consult with a qualified financial advisor before making investment decisions.

## Support

For support, email support@example.com or create an issue in the GitHub repository.

---

**Made with ❤️ using Streamlit and Python**