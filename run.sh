#!/bin/bash

# Flask Weather App Run Script

echo "🌤️ Starting Flask Weather App..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install/update dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "📝 Creating .env file from template..."
    cp .env.template .env
    echo "⚠️  Please edit .env file and add your API keys!"
    echo "   - DeepSeek API Key: https://platform.deepseek.com/api_keys"
    echo "   - OpenWeatherMap API Key: https://openweathermap.org/appid"
    read -p "Press Enter after adding API keys..."
fi

# Load environment variables
export $(grep -v '^#' .env | xargs)

# Check API keys
if [[ "$DEEPSEEK_API_KEY" == "your_deepseek_api_key_here" ]]; then
    echo "❌ DeepSeek API key not set in .env file"
    exit 1
fi

if [[ "$OPENWEATHER_API_KEY" == "your_openweather_api_key_here" ]]; then
    echo "❌ OpenWeatherMap API key not set in .env file"
    exit 1
fi

# Run the Flask app
echo "🚀 Starting Flask development server..."
echo "📱 Open: http://localhost:5000"
echo "🛑 Press Ctrl+C to stop"

python app.py
