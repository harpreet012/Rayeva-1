#!/bin/bash

# First-time setup script for macOS/Linux

echo ""
echo "========================================"
echo "Sustainability Commerce System Setup"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

echo "[1/4] Python is installed: $(python3 --version)"
echo ""

# Create virtual environment
echo "[2/4] Creating virtual environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists. Skipping creation."
else
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment"
        exit 1
    fi
fi
echo "Virtual environment created/found."
echo ""

# Activate virtual environment
echo "[3/4] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi
echo "Virtual environment activated."
echo ""

# Install dependencies
echo "[4/4] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "Dependencies installed successfully."
echo ""

# Check for .env file
if [ ! -f ".env" ]; then
    echo ""
    echo "IMPORTANT: Create .env file"
    echo "========================================"
    echo "1. Copy .env.example to .env:"
    echo "   cp .env.example .env"
    echo ""
    echo "2. Edit .env and add your OpenAI API key:"
    echo "   nano .env"
    echo "   # Or use your preferred editor"
    echo ""
    echo "   Set: OPENAI_API_KEY=sk-your-key-here"
    echo ""
    echo "3. Get your API key from:"
    echo "   https://platform.openai.com/account/api-keys"
    echo ""
    echo "4. Once configured, run:"
    echo "   python app.py"
    echo "========================================"
    echo ""
else
    echo ".env file found. Proceeding..."
fi

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Make sure you have created .env file with OpenAI API key"
echo "2. Run: python test_setup.py (to verify installation)"
echo "3. Run: python app.py (to start the application)"
echo ""
echo "Application will be available at: http://localhost:5000"
echo ""
