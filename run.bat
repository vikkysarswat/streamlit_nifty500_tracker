@echo off
echo 🚀 Starting Financial Analytics Dashboard...
echo 📊 Loading stock data and initializing components...

REM Check if virtual environment exists
if not exist "financial_env" (
    echo 📦 Creating virtual environment...
    python -m venv financial_env
)

REM Activate virtual environment
call financial_env\Scripts\activate

REM Install/update dependencies
echo 🔄 Checking dependencies...
pip install -r requirements.txt --quiet

REM Start the application
echo 🌐 Starting Streamlit server...
echo 📈 Access the dashboard at: http://localhost:8501
echo.
streamlit run app.py
pause
