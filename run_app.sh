#!/bin/bash

# N'Ko Lab Studio Planner - Quick Start Script

echo "=========================================="
echo "N'Ko Lab Studio Equipment Planner"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed."
    echo "Please install Python 3.8 or higher from https://www.python.org/"
    exit 1
fi

echo "Python version:"
python3 --version
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created."
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install/update dependencies
echo "Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt

echo ""
echo "=========================================="
echo "Starting N'Ko Lab Studio Planner..."
echo "=========================================="
echo ""
echo "The app will open in your browser."
echo "Press Ctrl+C to stop the application."
echo ""

# Run the Streamlit app
streamlit run studio_planner_app.py


