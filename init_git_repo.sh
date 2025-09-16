#!/bin/bash

# Financial Analytics Dashboard - Git Repository Setup Script
# This script initializes a Git repository and pushes the code to GitHub

echo "🔧 Git Repository Setup for Financial Analytics Dashboard"
echo "======================================================="

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install Git first."
    exit 1
fi

# Initialize git repository if not already initialized
if [ ! -d ".git" ]; then
    echo "📁 Initializing Git repository..."
    git init
    echo "   ✅ Git repository initialized"
else
    echo "📁 Git repository already exists"
fi

# Configure git user (if not already configured)
echo "👤 Checking Git configuration..."
if [ -z "$(git config user.name)" ]; then
    read -p "Enter your Git username: " git_username
    git config user.name "$git_username"
fi

if [ -z "$(git config user.email)" ]; then
    read -p "Enter your Git email: " git_email
    git config user.email "$git_email"
fi

echo "   ✅ Git user configured as: $(git config user.name) <$(git config user.email)>"

# Add all files to git
echo "📦 Adding files to Git..."
git add .

# Create initial commit with detailed message
echo "💾 Creating initial commit..."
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

echo "   ✅ Initial commit created"

# Check if remote repository URL is provided
read -p "🌐 Enter your GitHub repository URL (e.g., https://github.com/username/repo.git): " repo_url

if [ ! -z "$repo_url" ]; then
    echo "🔗 Adding remote repository..."

    # Remove existing origin if it exists
    git remote remove origin 2>/dev/null || true

    # Add new remote
    git remote add origin "$repo_url"

    echo "📤 Pushing to GitHub..."

    # Create and push to main branch
    git branch -M main

    # Push with detailed progress
    if git push -u origin main; then
        echo ""
        echo "🎉 Successfully pushed to GitHub!"
        echo "🌐 Repository URL: $repo_url"
        echo "📋 Your repository now contains:"
        echo "   • Complete Streamlit application"
        echo "   • Technical and fundamental analysis modules"
        echo "   • User authentication system"
        echo "   • Documentation and setup scripts"
        echo "   • Requirements and configuration files"
        echo ""
        echo "🚀 Next steps:"
        echo "   1. Clone the repository on any machine"
        echo "   2. Run: python setup.py"
        echo "   3. Start the app: streamlit run app.py"
        echo ""
        echo "📖 Check README.md for detailed setup instructions"
    else
        echo "❌ Failed to push to GitHub. Please check:"
        echo "   • Repository URL is correct"
        echo "   • You have push access to the repository"
        echo "   • Your Git credentials are configured"
        echo ""
        echo "💡 You can manually push later using:"
        echo "   git push -u origin main"
    fi
else
    echo "⚠️  No remote repository added. You can add it later using:"
    echo "   git remote add origin <your-repo-url>"
    echo "   git push -u origin main"
fi

# Display repository status
echo ""
echo "📊 Repository Status:"
echo "   Branch: $(git branch --show-current)"
echo "   Commits: $(git rev-list --count HEAD)"
echo "   Files tracked: $(git ls-files | wc -l)"

# Create additional helpful files
echo ""
echo "📝 Creating additional project files..."

# Create a deployment guide
cat > DEPLOYMENT.md << 'EOF'
# Deployment Guide

## Local Development Setup

1. **Clone the repository:**
```bash
git clone <your-repo-url>
cd financial-analytics-dashboard
```

2. **Run the setup script:**
```bash
python setup.py
```

3. **Start the application:**
```bash
# Using the run script
./run.sh  # Unix/Linux/Mac
run.bat   # Windows

# Or manually
streamlit run app.py
```

## Cloud Deployment Options

### Streamlit Cloud (Recommended)
1. Fork/import your repository to Streamlit Cloud
2. Connect your GitHub repository
3. Deploy with one click
4. Environment variables: None required for basic setup

### Heroku Deployment
1. Create a `Procfile`:
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

2. Create `runtime.txt`:
```
python-3.9.16
```

3. Deploy to Heroku:
```bash
heroku create your-app-name
git push heroku main
```

### Docker Deployment
1. Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY . .
RUN pip install -r requirements.txt

EXPOSE 8501

CMD ["streamlit", "run", "app.py"]
```

2. Build and run:
```bash
docker build -t financial-dashboard .
docker run -p 8501:8501 financial-dashboard
```

## Environment Configuration

### Required Environment Variables
- None for basic operation
- Optional: Set custom API keys for extended features

### Security Considerations
- Change default passwords in production
- Use HTTPS for sensitive data
- Consider database integration for user management
- Implement rate limiting for API calls

## Performance Optimization
- Enable caching for better performance
- Consider Redis for session management
- Monitor API rate limits
- Optimize data fetching intervals
EOF

# Create a simple license file
cat > LICENSE << 'EOF'
MIT License

Copyright (c) 2025 Financial Analytics Dashboard

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
EOF

# Create a contributing guide
cat > CONTRIBUTING.md << 'EOF'
# Contributing to Financial Analytics Dashboard

Thank you for your interest in contributing! Here's how you can help improve this project.

## Development Setup

1. Fork the repository
2. Clone your fork locally
3. Create a new branch for your feature
4. Make your changes
5. Test thoroughly
6. Submit a pull request

## Code Style

- Follow PEP 8 for Python code
- Use descriptive variable and function names
- Add comments for complex logic
- Include docstrings for functions and classes

## Feature Requests

- Open an issue describing the feature
- Explain the use case and benefits
- Provide mockups or examples if applicable

## Bug Reports

- Include steps to reproduce the issue
- Provide error messages and logs
- Specify your environment (OS, Python version, etc.)

## Areas for Contribution

- New technical indicators
- Additional fundamental analysis metrics
- UI/UX improvements
- Performance optimizations
- Documentation improvements
- Test coverage expansion

## Pull Request Guidelines

- Keep changes focused and atomic
- Write clear commit messages
- Update documentation if needed
- Test your changes thoroughly
- Follow the existing code style
EOF

echo "   ✅ Created DEPLOYMENT.md, LICENSE, and CONTRIBUTING.md"

# Add the new files to git
git add DEPLOYMENT.md LICENSE CONTRIBUTING.md 2>/dev/null || true

# Create a final status summary
echo ""
echo "✨ Git Setup Complete!"
echo "======================================================="
echo "📁 Project Structure Created:"
echo "   ├── app.py                    (Main Streamlit app)"
echo "   ├── pages/"
echo "   │   ├── technical_analysis.py (Technical indicators)"
echo "   │   └── fundamental_analysis.py (Financial ratios)"
echo "   ├── requirements.txt          (Dependencies)"
echo "   ├── setup.py                  (Setup script)"
echo "   ├── README.md                 (Documentation)"
echo "   ├── DEPLOYMENT.md             (Deployment guide)"
echo "   ├── CONTRIBUTING.md           (Contribution guide)"
echo "   ├── LICENSE                   (MIT License)"
echo "   ├── .gitignore                (Git ignore rules)"
echo "   ├── run.sh / run.bat          (Run scripts)"
echo "   └── init_git_repo.sh          (This script)"
echo ""
echo "🔗 Git Repository Status:"
echo "   Status: Initialized and ready"
echo "   Branch: main"
echo "   Remote: ${repo_url:-'Not configured'}"
echo ""
echo "🚀 Ready for Development!"
echo "   • Clone this repository anywhere"
echo "   • Run 'python setup.py' to set up"
echo "   • Start coding and contributing!"
echo ""
echo "📚 Next Steps:"
echo "   1. Review README.md for full documentation"
echo "   2. Check DEPLOYMENT.md for deployment options"
echo "   3. See CONTRIBUTING.md for development guidelines"
echo "   4. Start the app with 'streamlit run app.py'"
echo ""
echo "💡 The repository is now ready for collaboration!"