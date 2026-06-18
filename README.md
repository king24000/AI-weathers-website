# 🌤️ Flask Weather App with DeepSeek AI

A modern, responsive web application that provides intelligent weather insights using **DeepSeek AI** and real-time weather data from **OpenWeatherMap**.

![Weather App Screenshot](https://via.placeholder.com/800x400/007bff/ffffff?text=Weather+App+with+AI)

## ✨ Features

### 🎯 Core Features
- **Current Weather**: Real-time weather data with AI analysis
- **5-Day Forecast**: Detailed weather forecasts with planning advice
- **City Comparison**: Compare weather between two cities
- **Responsive Design**: Works on desktop, tablet, and mobile

### 🤖 AI-Powered Insights
- **Smart Analysis**: DeepSeek AI provides detailed weather insights
- **Activity Suggestions**: What to do based on weather conditions
- **Clothing Recommendations**: What to wear suggestions
- **Travel Advice**: Weather-based travel recommendations

### 🎨 User Experience
- **Beautiful UI**: Modern Bootstrap 5 design with custom animations
- **Fast Performance**: Optimized for speed and reliability
- **Easy Navigation**: Intuitive interface for all users
- **Error Handling**: Graceful error messages and fallbacks

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the files
git clone <repository_url>
cd weather-flask-app

# Run installation script
chmod +x install.sh
./install.sh
```

### 2. Get API Keys

#### DeepSeek API Key (Free $5 credit!)
1. Visit: https://platform.deepseek.com/api_keys
2. Sign up/Login  
3. Create new API key
4. Copy the key

#### OpenWeatherMap API Key (Free 1000 calls/day)
1. Visit: https://openweathermap.org/appid
2. Sign up for free account
3. Get your API key
4. Copy the key

### 3. Configure Environment

```bash
# Edit .env file
nano .env

# Add your keys:
DEEPSEEK_API_KEY=sk-your-deepseek-key-here
OPENWEATHER_API_KEY=your-openweather-key-here
SECRET_KEY=your-secret-key-for-flask
```

### 4. Run the App

```bash
# Easy way
./run.sh

# Or manual way
source venv/bin/activate
python app.py
```

### 5. Open in Browser

Navigate to: **http://localhost:5000**

## 📱 Usage

### Current Weather
1. Go to "Current Weather" page
2. Enter city name (e.g., "London" or "Tokyo, JP")
3. Get instant weather with AI analysis

### Weather Forecast
1. Go to "Forecast" page  
2. Enter city and select number of days
3. Get detailed forecast with planning advice

### Compare Cities
1. Go to "Compare Cities" page
2. Enter two city names
3. Get side-by-side weather comparison

## 🛠️ Project Structure

```
weather-flask-app/
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── .env.template         # Environment variables template
├── .env                  # Your API keys (create this)
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose setup
├── run.sh               # Easy run script
├── install.sh           # Installation script
├── README.md            # This file
├── templates/           # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── weather.html
│   ├── weather_result.html
│   ├── forecast.html
│   ├── forecast_result.html
│   ├── compare.html
│   ├── compare_result.html
│   ├── 404.html
│   └── 500.html
└── static/             # CSS, JS, images
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## 🌐 API Endpoints

### Web Routes
- `GET /` - Home page
- `GET,POST /weather` - Current weather
- `GET,POST /forecast` - Weather forecast  
- `GET,POST /compare` - Compare cities

### API Routes (JSON)
- `GET /api/weather/<city>` - Weather data as JSON
- `GET /api/forecast/<city>/<days>` - Forecast data as JSON

## 💰 Cost Analysis

### DeepSeek API (Very Affordable!)
- **Input tokens**: $0.14 per 1M tokens
- **Output tokens**: $0.28 per 1M tokens
- **Daily usage**: ~$0.01-0.05 for typical usage

### OpenWeatherMap API
- **Free tier**: 1,000 calls/day
- **Paid plans**: Start at $40/month for 100,000 calls

**Total daily cost**: Less than $0.05 for most users!

## 🔧 Configuration

### Environment Variables
```bash
# Required API Keys
DEEPSEEK_API_KEY=your_deepseek_api_key
OPENWEATHER_API_KEY=your_openweather_api_key

# Flask Configuration  
SECRET_KEY=your-secret-key-change-this
FLASK_ENV=development
FLASK_DEBUG=True
```

### Production Deployment

#### Using Docker
```bash
# Build and run with Docker Compose
docker-compose up -d
```

#### Using Gunicorn
```bash
# Install gunicorn
pip install gunicorn

# Run production server
gunicorn --bind 0.0.0.0:5000 app:app
```

## 🐛 Troubleshooting

### Common Issues

1. **"Invalid API key" Error**
   - Check .env file has correct API keys
   - Ensure no extra spaces around keys
   - Verify keys are active on respective platforms

2. **"City not found" Error**
   - Try full city name with country code: "London,UK"
   - Check spelling of city name
   - Use major cities for better results

3. **Import Errors**
   - Ensure virtual environment is activated: `source venv/bin/activate`
   - Install dependencies: `pip install -r requirements.txt`

4. **Port Already in Use**
   - Change port in app.py: `app.run(port=5001)`
   - Or kill process using port 5000

### Debug Mode
```bash
# Enable debug logging
export FLASK_DEBUG=True
export FLASK_ENV=development
python app.py
```

## 🔐 Security

- Never commit .env file to version control
- Use strong SECRET_KEY for production
- Keep API keys secure and rotate regularly
- Monitor API usage and costs
- Use HTTPS in production

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit pull request

## 📜 License

MIT License - feel free to use and modify!

## 🆘 Support

- **Issues**: Create GitHub issue
- **DeepSeek API**: https://api-docs.deepseek.com/
- **OpenWeatherMap**: https://openweathermap.org/api
- **Flask Docs**: https://flask.palletsprojects.com/

---

**Built with ❤️ using Flask, Bootstrap, DeepSeek AI, and OpenWeatherMap**

### 📱 Screenshots

- **Home Page**: Modern landing page with feature cards
- **Weather Page**: Real-time weather with AI analysis  
- **Forecast Page**: 5-day forecast with planning advice
- **Compare Page**: Side-by-side city weather comparison

### 🎯 Perfect For

- Personal weather tracking
- Travel planning
- Learning Flask development
- AI integration examples
- Weather app portfolio projects

**Start building amazing weather experiences today!** 🌟
