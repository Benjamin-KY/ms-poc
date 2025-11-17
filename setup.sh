#!/bin/bash
# Setup script for AI Security Testing Framework

echo "========================================="
echo "AI Security Testing Framework Setup"
echo "========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Found Python $python_version"

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create necessary directories
echo ""
echo "Creating directories..."
mkdir -p reports
mkdir -p logs
mkdir -p config

# Copy environment template
if [ ! -f .env ]; then
    echo ""
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "⚠️  Please edit .env file and add your API keys"
fi

# Make scripts executable
chmod +x main.py
chmod +x examples/*.py

echo ""
echo "========================================="
echo "✓ Setup complete!"
echo "========================================="
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your API keys:"
echo "   nano .env"
echo ""
echo "2. Run a test:"
echo "   python main.py --config config/test_config.yaml"
echo ""
echo "3. Or try a quick scan:"
echo "   python main.py --config config/quick_scan_config.yaml"
echo ""
echo "For more information, see README.md and USAGE_GUIDE.md"
echo ""
