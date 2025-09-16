#!/usr/bin/env python3
"""
Setup script for Financial Analytics Dashboard
This script sets up the project structure and installs dependencies
"""

import os
import subprocess
import sys
from pathlib import Path


def create_directory_structure():
    """Create the project directory structure"""
    print("📁 Creating directory structure...")

    directories = [
        "pages",
        "data",
        "logs",
        "assets"
    ]

    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"   ✅ Created: {directory}/")


def install_dependencies():
    """Install Python dependencies"""
    print("📦 Installing dependencies...")

    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("   ✅ Dependencies installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"   ❌ Error installing dependencies: {e}")
        return False
    return True


def create_sample_data():
    """Create sample data files if they don't exist"""
    print("📊 Setting up sample data...")

    # Create expanded NIFTY 500 companies list
    nifty500_companies = {
        # Large Cap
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
        'POWERGRID.NS': 'Power Grid Corporation of India Limited',

        # Mid Cap
        'ADANIPORTS.NS': 'Adani Ports and Special Economic Zone Limited',
        'BAJFINANCE.NS': 'Bajaj Finance Limited',
        'BAJAJFINSV.NS': 'Bajaj Finserv Limited',
        'HCLTECH.NS': 'HCL Technologies Limited',
        'HEROMOTOCO.NS': 'Hero MotoCorp Limited',
        'DRREDDY.NS': 'Dr. Reddys Laboratories Limited',
        'CIPLA.NS': 'Cipla Limited',
        'TECHM.NS': 'Tech Mahindra Limited',
        'JSWSTEEL.NS': 'JSW Steel Limited',
        'TATAMOTORS.NS': 'Tata Motors Limited',

        # Banking
        'HDFCLIFE.NS': 'HDFC Life Insurance Company Limited',
        'SBILIFE.NS': 'SBI Life Insurance Company Limited',
        'ICICIGI.NS': 'ICICI Lombard General Insurance Company Limited',
        'BAJAJ-AUTO.NS': 'Bajaj Auto Limited',
        'M&M.NS': 'Mahindra & Mahindra Limited',

        # IT Services
        'MINDTREE.NS': 'Mindtree Limited',
        'MPHASIS.NS': 'Mphasis Limited',
        'LTI.NS': 'Larsen & Toubro Infotech Limited',

        # Pharma
        'BIOCON.NS': 'Biocon Limited',
        'DIVISLAB.NS': 'Divis Laboratories Limited',
        'LUPIN.NS': 'Lupin Limited',

        # Consumer
        'BRITANNIA.NS': 'Britannia Industries Limited',
        'DABUR.NS': 'Dabur India Limited',
        'GODREJCP.NS': 'Godrej Consumer Products Limited',
        'MARICO.NS': 'Marico Limited',

        # Infrastructure
        'GAIL.NS': 'GAIL (India) Limited',
        'NTPC.NS': 'NTPC Limited',
        'ONGC.NS': 'Oil and Natural Gas Corporation Limited',
        'IOC.NS': 'Indian Oil Corporation Limited',
        'BPCL.NS': 'Bharat Petroleum Corporation Limited'
    }

    # Save companies data
    import json
    with open('data/nifty500_companies.json', 'w',encoding="utf-8") as f:
        json.dump(nifty500_companies, f, indent=2,ensure_ascii=False)

    print(f"   ✅ Created companies data with {len(nifty500_companies)} stocks")


def setup_streamlit_config():
    """Setup Streamlit configuration"""
    print("⚙️ Setting up Streamlit configuration...")

    config_dir = Path.home() / ".streamlit"
    config_dir.mkdir(exist_ok=True)

    config_content = """
[general]
dataFrameSerialization = "legacy"

[theme]
primaryColor = "#FF4B4B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"

[server]
runOnSave = true
port = 8501

[browser]
gatherUsageStats = false
"""

    config_file = config_dir / "config.toml"
    with open(config_file, 'w',encoding="utf-8") as f:
        f.write(config_content.strip())

    print("   ✅ Streamlit configuration created")


def create_run_script():
    """Create a run script for easy startup"""
    print(" Creating run script...")

    run_script_content = """#!/bin/bash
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
"""

    with open('run.sh', 'w',encoding="utf-8") as f:
        f.write(run_script_content)

    # Make executable on Unix systems
    if os.name != 'nt':
        os.chmod('run.sh', 0o755)

    # Create Windows batch file
    bat_content = """@echo off
echo 🚀 Starting Financial Analytics Dashboard...
echo 📊 Loading stock data and initializing components...

REM Check if virtual environment exists
if not exist "financial_env" (
    echo 📦 Creating virtual environment...
    python -m venv financial_env
)

REM Activate virtual environment
call financial_env\\Scripts\\activate

REM Install/update dependencies
echo 🔄 Checking dependencies...
pip install -r requirements.txt --quiet

REM Start the application
echo 🌐 Starting Streamlit server...
echo 📈 Access the dashboard at: http://localhost:8501
echo.
streamlit run app.py
pause
"""

    with open('run.bat', 'w',encoding="utf-8") as f:
        f.write(bat_content)

    print("   ✅ Run scripts created (run.sh for Unix, run.bat for Windows)")


def display_completion_message():
    """Display setup completion message"""
    print("\n" + "=" * 60)
    print("🎉 Financial Analytics Dashboard Setup Complete!")
    print("=" * 60)
    print("\n📋 Quick Start Guide:")
    print("   1. Run the application:")
    print("      • Unix/Linux/Mac: ./run.sh")
    print("      • Windows: run.bat")
    print("      • Manual: streamlit run app.py")
    print("\n   2. Open your browser to: http://localhost:8501")
    print("\n   3. Register a new account or login")
    print("\n   4. Start analyzing stocks!")
    print("\n📊 Features included:")
    print("   • User authentication system")
    print("   • Real-time stock data analysis")
    print("   • Technical analysis with 15+ indicators")
    print("   • Fundamental analysis and peer comparison")
    print("   • Interactive charts and visualizations")
    print("\n📚 Documentation: Check README.md for detailed information")
    print("\n⚠️  Note: First run may take longer as it downloads stock data")
    print("=" * 60)


def main():
    """Main setup function"""
    print("🏗️  Financial Analytics Dashboard Setup")
    print("=" * 50)

    try:
        create_directory_structure()

        if install_dependencies():
            create_sample_data()
            setup_streamlit_config()
            create_run_script()
            display_completion_message()
        else:
            print("\n❌ Setup failed due to dependency installation issues")
            print("   Please check your Python installation and try again")

    except Exception as e:
        print(f"\n❌ Setup failed with error: {e}")
        print("   Please check the error message and try again")


if __name__ == "__main__":
    main()