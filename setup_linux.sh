#!/bin/bash
set -e

echo "=================================================="
echo "Trade Notifier Bot - Linux Setup"
echo "=================================================="
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "✗ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv_linux

# Activate virtual environment
echo "Activating virtual environment..."
source venv_linux/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip wheel setuptools

# Install requirements
echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "=================================================="
echo "✓ Setup completed successfully!"
echo "=================================================="
echo ""
echo "To activate the virtual environment, run:"
echo "  source venv_linux/bin/activate"
echo ""
echo "Then configure .env file with your Telegram credentials"
echo "and run the bot with:"
echo "  python -m src.main"
echo ""
