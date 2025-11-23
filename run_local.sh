#!/bin/bash

# HoloCrypt Local Deployment Script
# This script runs the Streamlit app locally

echo "🔐 Starting HoloCrypt Streamlit App..."
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if Streamlit is installed
if ! python3 -c "import streamlit" &> /dev/null
then
    echo "📦 Installing required packages..."
    python3 -m pip install -r requirements.txt
fi

# Run the Streamlit app
echo "✅ Launching Streamlit app on http://localhost:8502"
echo ""
python3 -m streamlit run streamlit_app.py --server.port 8502
