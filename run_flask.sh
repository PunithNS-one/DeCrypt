#!/bin/bash

# HoloCrypt Flask API Server Runner

echo "🔐 Starting HoloCrypt Flask API..."
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "❌ Python 3 is not installed"
    exit 1
fi

# Install dependencies if needed
if ! python3 -c "import flask" &> /dev/null
then
    echo "📦 Installing dependencies..."
    python3 -m pip install -r requirements.txt
fi

# Set environment variables
export FLASK_APP=app.py
export FLASK_ENV=development

# Run the Flask app
echo "✅ Starting Flask server..."
echo "📍 API: http://localhost:5000"
echo "📖 Docs: http://localhost:5000/api/docs"
echo ""

python3 app.py
