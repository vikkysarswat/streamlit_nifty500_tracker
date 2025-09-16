#!/bin/bash
# Financial Analytics Dashboard Runner

echo "🚀 Starting Financial Analytics Dashboard..."
echo "📊 Loading stock data and initializing components..."

# Check if virtual environment exists
if [ ! -d "financial_env" ]; then
    echo "📦 Creating virtual environment..."
    python -m venv financial_env
fi

# Activate virtual environment
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source financial_env/Scripts/activate
else
    source financial_env/bin/activate
fi

# Install/update dependencies
echo "🔄 Checking dependencies..."
pip install -r requirements.txt --quiet

# Start the application
echo "🌐 Starting Streamlit server..."
echo "📈 Access the dashboard at: http://localhost:8501"
echo ""
streamlit run app.py
