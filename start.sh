#!/bin/bash
# FinLog - Budget Tracker Startup Script

echo "Starting FinLog Budget Tracker..."
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
    echo ""
fi

# Activate virtual environment
source .venv/bin/activate

# Check if dependencies are installed
if ! pip show Flask > /dev/null 2>&1; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
    echo ""
fi

# Start the server
echo "Server starting on http://localhost:3000"
echo "Press Ctrl+C to stop the server"
echo ""
python app.py
