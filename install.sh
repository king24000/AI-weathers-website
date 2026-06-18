#!/bin/bash

# Flask Weather App Installation Script

echo "🌤️ Installing Flask Weather App..."

# Check Python version
python_version=$(python3 --version 2>&1 | grep -o '[0-9]\+\.[0-9]\+')
echo "📍 Python version: $python_version"

if [ ! command -v python3 &> /dev/null ]; then
    echo "❌ Python 3 is required but not installed"
    exit 1
fi

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Copy environment template
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cp .env.template .env
    echo "⚠️  Please edit .env file and add your API keys!"
fi

# Make scripts executable
chmod +x run.sh
chmod +x install.sh

echo "✅ Installation complete!"
echo ""
echo "📋 Next steps:"
echo "1. Edit .env file and add your API keys:"
echo "   - DeepSeek API Key: https://platform.deepseek.com/api_keys"
echo "   - OpenWeatherMap API Key: https://openweathermap.org/appid"
echo ""
echo "2. Run the app:"
echo "   ./run.sh"
echo ""
echo "3. Open browser:"
echo "   http://localhost:5000"
