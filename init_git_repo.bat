@echo off
setlocal enabledelayedexpansion

REM Financial Analytics Dashboard - Git Repository Setup Script (Windows)
REM This script initializes a Git repository and pushes the code to GitHub

echo 🔧 Git Repository Setup for Financial Analytics Dashboard
echo =======================================================

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Git is not installed. Please install Git first.
    echo    Download from: https://git-scm.com/download/win
    pause
    exit /b 1
)

REM Initialize git repository if not already initialized
if not exist ".git" (
    echo 📁 Initializing Git repository...
    git init
    echo    ✅ Git repository initialized
) else (
    echo 📁 Git repository already exists
)

REM Configure git user if not already configured
echo 👤 Checking Git configuration...

for /f "delims=" %%i in ('git config user.name 2^>nul') do set git_user_name=%%i
if "!git_user_name!"=="" (
    set /p git_username="Enter your Git username: "
    git config user.name "!git_username!"
)

for /f "delims=" %%i in ('git config user.email 2^>nul') do set git_user_email=%%i
if "!git_user_email!"=="" (
    set /p git_email="Enter your Git email: "
    git config user.email "!git_email!"
)

for /f "delims=" %%i in ('git config user.name') do set current_name=%%i
for /f "delims=" %%i in ('git config user.email') do set current_email=%%i
echo    ✅ Git user configured as: !current_name! ^<!current_email!^>

REM Add all files to git
echo 📦 Adding files to Git...
git add .

REM Create initial commit with detailed message
echo 💾 Creating initial commit...
git commit -m "Initial commit: Financial Analytics Dashboard

🎯 Features implemented:
- User authentication system with secure login/registration
- Stock analysis dashboard with real-time data from Yahoo Finance
- Technical analysis module with 15+ indicators (RSI, MACD, Bollinger Bands, etc.)
- Fundamental analysis with financial ratios and peer comparison
- Interactive charts using Plotly
- Support for NIFTY 500 companies
- Multiple timeframe analysis (Daily, Weekly, Monthly)
- Volume analysis and trading signals
- Clean and responsive UI using Streamlit

🛠️ Technical stack:
- Python 3.8+
- Streamlit for web interface
- yfinance for stock data
- Plotly for interactive charts
- Pandas/NumPy for data processing
- TA library for technical indicators

📊 Ready for deployment and further development!"

echo    ✅ Initial commit created

REM Check if remote repository URL is provided
set /p repo_url="🌐 Enter your GitHub repository URL (e.g., https://github.com/username/repo.git): "

if not "!repo_url!"=="" (
    echo 🔗 Adding remote repository...

    REM Remove existing origin if it exists
    git remote remove origin >nul 2>&1

    REM Add new remote
    git remote add origin "!repo_url!"

    echo 📤 Pushing to GitHub...

    REM Create and push to main branch
    git branch -M main

    REM Push with detailed progress
    git push -u origin main
    if !errorlevel! equ 0 (
        echo.
        echo 🎉 Successfully pushed to GitHub!
        echo 🌐 Repository URL: !repo_url!
        echo 📋 Your repository now contains:
        echo    • Complete Streamlit application
        echo    • Technical and fundamental analysis modules
        echo    • User authentication system
        echo    • Documentation and setup scripts
        echo    • Requirements and configuration files
        echo.
        echo 🚀 Next steps:
        echo    1. Clone the repository on any machine
        echo    2. Run: python setup.py
        echo    3. Start the app: streamlit run app.py
        echo.
        echo 📖 Check README.md for detailed setup instructions
    ) else (
        echo ❌ Failed to push to GitHub. Please check:
        echo    • Repository URL is correct
        echo    • You have push access to the repository
        echo    • Your Git credentials are configured
        echo.
        echo 💡 You can manually push later using:
        echo    git push -u origin main
    )
) else (
    echo ⚠️  No remote repository added. You can add it later using:
    echo    git remote add origin ^<your-repo-url^>
    echo    git push -u origin main
)

REM Display repository status
echo.
echo 📊 Repository Status:
for /f "delims=" %%i in ('git branch --show-current') do set current_branch=%%i
for /f %%i in ('git rev-list --count HEAD') do set commit_count=%%i
for /f %%i in ('git ls-files ^| find /c /v ""') do set file_count=%%i

echo    Branch: !current_branch!
echo    Commits: !commit_count!
echo    Files tracked: !file_count!

REM Create additional helpful files
echo.
echo 📝 Creating additional project files...

REM Create deployment guide
echo # Deployment Guide > DEPLOYMENT.md
echo. >> DEPLOYMENT.md
echo ## Local Development Setup >> DEPLOYMENT.md
echo. >> DEPLOYMENT.md
echo 1. **Clone the repository:** >> DEPLOYMENT.md
echo ```bash >> DEPLOYMENT.md
echo git clone ^<your-repo-url^> >> DEPLOYMENT.md
echo cd financial-analytics-dashboard >> DEPLOYMENT.md
echo ``` >> DEPLOYMENT.md
echo. >> DEPLOYMENT.md
echo 2. **Run the setup script:** >> DEPLOYMENT.md
echo ```bash >> DEPLOYMENT.md
echo python setup.py >> DEPLOYMENT.md
echo ``` >> DEPLOYMENT.md
echo. >> DEPLOYMENT.md
echo 3. **Start the application:** >> DEPLOYMENT.md
echo ```bash >> DEPLOYMENT.md
echo # Using the run script >> DEPLOYMENT.md
echo ./run.sh  # Unix/Linux/Mac >> DEPLOYMENT.md
echo run.bat   # Windows >> DEPLOYMENT.md
echo. >> DEPLOYMENT.md
echo # Or manually >> DEPLOYMENT.md
echo streamlit run app.py >> DEPLOYMENT.md
echo ``` >> DEPLOYMENT.md

REM Create license file
echo MIT License > LICENSE
echo. >> LICENSE
echo Copyright (c) 2025 Financial Analytics Dashboard >> LICENSE
echo. >> LICENSE
echo Permission is hereby granted, free of charge, to any person obtaining a copy >> LICENSE
echo of this software and associated documentation files (the "Software"), to deal >> LICENSE
echo in the Software without restriction, including without limitation the rights >> LICENSE
echo to use, copy, modify, merge, publish, distribute, sublicense, and/or sell >> LICENSE
echo copies of the Software, and to permit persons to whom the Software is >> LICENSE
echo furnished to do so, subject to the following conditions: >> LICENSE
echo. >> LICENSE
echo The above copyright notice and this permission notice shall be included in all >> LICENSE
echo copies or substantial portions of the Software. >> LICENSE
echo. >> LICENSE
echo THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR >> LICENSE
echo IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, >> LICENSE
echo FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE >> LICENSE
echo AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER >> LICENSE
echo LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, >> LICENSE
echo OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE >> LICENSE
echo SOFTWARE. >> LICENSE

REM Create contributing guide
echo # Contributing to Financial Analytics Dashboard > CONTRIBUTING.md
echo. >> CONTRIBUTING.md
echo Thank you for your interest in contributing! Here's how you can help improve this project. >> CONTRIBUTING.md
echo. >> CONTRIBUTING.md
echo ## Development Setup >> CONTRIBUTING.md
echo. >> CONTRIBUTING.md
echo 1. Fork the repository >> CONTRIBUTING.md
echo 2. Clone your fork locally >> CONTRIBUTING.md
echo 3. Create a new branch for your feature >> CONTRIBUTING.md
echo 4. Make your changes >> CONTRIBUTING.md
echo 5. Test thoroughly >> CONTRIBUTING.md
echo 6. Submit a pull request >> CONTRIBUTING.md

echo    ✅ Created DEPLOYMENT.md, LICENSE, and CONTRIBUTING.md

REM Add the new files to git
git add DEPLOYMENT.md LICENSE CONTRIBUTING.md >nul 2>&1

REM Create a final status summary
echo.
echo ✨ Git Setup Complete!
echo =======================================================
echo 📁 Project Structure Created:
echo    ├── app.py                    (Main Streamlit app)
echo    ├── pages/
echo    │   ├── technical_analysis.py (Technical indicators)
echo    │   └── fundamental_analysis.py (Financial ratios)
echo    ├── requirements.txt          (Dependencies)
echo    ├── setup.py                  (Setup script)
echo    ├── README.md                 (Documentation)
echo    ├── DEPLOYMENT.md             (Deployment guide)
echo    ├── CONTRIBUTING.md           (Contribution guide)
echo    ├── LICENSE                   (MIT License)
echo    ├── .gitignore                (Git ignore rules)
echo    ├── run.sh / run.bat          (Run scripts)
echo    └── init_git_repo.bat         (This script)
echo.
echo 🔗 Git Repository Status:
echo    Status: Initialized and ready
echo    Branch: main
if not "!repo_url!"=="" (
    echo    Remote: !repo_url!
) else (
    echo    Remote: Not configured
)
echo.
echo 🚀 Ready for Development!
echo    • Clone this repository anywhere
echo    • Run 'python setup.py' to set up
echo    • Start coding and contributing!
echo.
echo 📚 Next Steps:
echo    1. Review README.md for full documentation
echo    2. Check DEPLOYMENT.md for deployment options
echo    3. See CONTRIBUTING.md for development guidelines
echo    4. Start the app with 'streamlit run app.py'
echo.
echo 💡 The repository is now ready for collaboration!
echo.
pause