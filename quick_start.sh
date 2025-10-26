#!/bin/bash
# Quick start script for Stock Sentiment Analyzer

echo "=== Stock Sentiment Analyzer - Quick Start ==="
echo

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if packages are installed
echo "Checking dependencies..."
python -c "import openai, pandas, numpy" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

# Check if .env file exists and has API key
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
fi

# Check if API key is set
if grep -q "your_openai_api_key_here" .env; then
    echo
    echo "⚠️  API KEY NOT SET!"
    echo "Please edit the .env file and add your OpenAI API key:"
    echo "   nano .env"
    echo "   # Replace 'your_openai_api_key_here' with your actual API key"
    echo
    echo "You can get an API key from: https://platform.openai.com/api-keys"
    echo
    echo "After setting the API key, run:"
    echo "   python example_usage.py"
else
    echo "✅ API key appears to be set in .env file"
    echo
    echo "Running basic test..."
    python test_installation.py
    echo
    echo "Running demo..."
    python demo_without_api.py
    echo
    echo "To run full examples with API:"
    echo "   python example_usage.py"
    echo "   python real_world_examples.py"
    echo "   python cli.py --text 'Apple (AAPL) is doing great!'"
fi

echo
echo "=== Quick Start Complete ==="

