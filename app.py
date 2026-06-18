from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
import requests
import os
from datetime import datetime
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'your-secret-key-change-this')

# Configuration
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "your_deepseek_api_key_here")
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "your_openweather_api_key_here")

class WeatherService:
    def __init__(self):
        self.deepseek_client = OpenAI(
            api_key=DEEPSEEK_API_KEY,
            base_url="https://api.deepseek.com"
        ) if DEEPSEEK_API_KEY != "your_deepseek_api_key_here" else None

    def get_weather(self, city):
        """Get current weather data"""
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather"
            params = {
                'q': city,
                'appid': OPENWEATHER_API_KEY,
                'units': 'metric'
            }

            response = requests.get(url, params=params, timeout=10)

            if response.status_code == 401:
                return {'error': 'Invalid API key. Please check your OpenWeatherMap API key.'}
            elif response.status_code == 404:
                return {'error': f'City "{city}" not found.'}
            elif response.status_code != 200:
                return {'error': f'Weather API error: {response.status_code}'}

            return response.json()

        except requests.exceptions.RequestException as e:
            return {'error': f'Network error: {str(e)}'}

    def get_forecast(self, city, days=7):
        """Get 7-day daily weather forecast using Open-Meteo"""
        try:
            # 1. Get coordinates using Open-Meteo's FREE Geocoding API
            geo_url = f"https://geocoding-api.open-meteo.com/v1/search"
            geo_params = {
                'name': city,
                'count': 1,
                'language': 'en',
                'format': 'json'
            }
            geo_resp = requests.get(geo_url, params=geo_params, timeout=10).json()
            
            results = geo_resp.get('results', [])
            if not results:
                return {'error': f'City "{city}" could not be located.'}
            
            lat = results[0].get('latitude')
            lon = results[0].get('longitude')
            
            if lat is None or lon is None:
                return {'error': 'Failed to resolve city coordinates.'}
            
            # 2. Get 7-day forecast from Open-Meteo
            meteo_url = "https://ensemble-api.open-meteo.com/v1/ensemble"
            meteo_params = {
                'latitude': lat,
                'longitude': lon,
                'daily': 'weather_code,temperature_2m_max,temperature_2m_min,wind_speed_10m_max',
                'timezone': 'auto',
                'models': 'icon_seamless',
                'forecast_days': days # Take up to 7
            }
            
            response = requests.get(meteo_url, params=meteo_params, timeout=10)
            if response.status_code != 200:
                print(f"Meteo Error: {response.status_code} - {response.text}")
                return {'error': 'Forecasting service is currently reaching capacity. Please try again later.'}
            
            data = response.json()
            daily = data.get('daily', {})
            
            # 3. Transform to compatible structure
            forecast_list = []
            time_data = daily.get('time', [])
            weather_codes = daily.get('weather_code', [])
            max_temps = daily.get('temperature_2m_max', [])
            min_temps = daily.get('temperature_2m_min', [])
            wind_speeds = daily.get('wind_speed_10m_max', [])

            for i in range(len(time_data)):
                try:
                    wmo_code = weather_codes[i] if i < len(weather_codes) else 0
                    forecast_list.append({
                        'dt_txt': f"{time_data[i]} 12:00:00",
                        'main': {
                            'temp': max_temps[i] if (i < len(max_temps) and max_temps[i] is not None) else 0,
                            'temp_max': max_temps[i] if (i < len(max_temps) and max_temps[i] is not None) else 0,
                            'temp_min': min_temps[i] if (i < len(min_temps) and min_temps[i] is not None) else 0,
                            'humidity': 0,
                            'feels_like': max_temps[i] if (i < len(max_temps) and max_temps[i] is not None) else 0
                        },
                        'weather': [{
                            'main': self._map_wmo_to_condition(wmo_code),
                            'description': self._map_wmo_to_desc(wmo_code)
                        }],
                        'wind': {
                            'speed': wind_speeds[i] if i < len(wind_speeds) else 0
                        }
                    })
                except Exception as loop_e:
                    print(f"Loop error at index {i}: {str(loop_e)}")
                    continue
                
            return {'list': forecast_list}

        except Exception as e:
            return {'error': f'Forecast Error: {str(e)}'}

        except Exception as e:
            return {'error': f'Extended Forecast Error: {str(e)}'}


    def _map_wmo_to_condition(self, code):
        """Map WMO weather codes to our condition strings"""
        if code == 0: return 'Clear'
        if code in [1, 2, 3]: return 'Clouds'
        if code in [45, 48]: return 'Mist'
        if code in [51, 53, 55]: return 'Drizzle'
        if code in [61, 63, 65, 80, 81, 82]: return 'Rain'
        if code in [71, 73, 75, 85, 86]: return 'Snow'
        if code in [95, 96, 99]: return 'Thunderstorm'
        return 'Clouds'

    def _map_wmo_to_desc(self, code):
        """Map WMO codes to human descriptions"""
        mapping = {
            0: "Clear Sky", 1: "Mainly Clear", 2: "Partly Cloudy", 3: "Overcast",
            45: "Foggy", 48: "Dense Fog", 51: "Light Drizzle", 61: "Slight Rain",
            63: "Moderate Rain", 65: "Heavy Rain", 71: "Slight Snow", 95: "Thunderstorm"
        }
        return mapping.get(code, "Variable Conditions")

    def get_ai_analysis(self, weather_data, city):
        """Get AI analysis using DeepSeek"""
        if not self.deepseek_client:
            return self._format_basic_weather(weather_data, city)

        try:
            prompt = f"""
            Analyze this weather data for {city} and provide user-friendly insights:

            Temperature: {weather_data['main']['temp']}°C (feels like {weather_data['main']['feels_like']}°C)
            Humidity: {weather_data['main']['humidity']}%
            Pressure: {weather_data['main']['pressure']} hPa
            Wind Speed: {weather_data['wind']['speed']} m/s
            Weather: {weather_data['weather'][0]['description']}
            Clouds: {weather_data['clouds']['all']}%

            Provide:
            1. Weather summary
            2. Clothing recommendations
            3. Activity suggestions
            4. Any warnings or advice

            Keep it conversational and helpful.
            """

            response = self.deepseek_client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": "You are a helpful weather assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=400
            )

            return response.choices[0].message.content

        except Exception as e:
            return self._format_basic_weather(weather_data, city)

    def _format_basic_weather(self, weather_data, city):
        """Fallback basic weather format"""
        return f"""
        🌤️ Weather in {city}:
        🌡️ Temperature: {weather_data['main']['temp']}°C
        💧 Humidity: {weather_data['main']['humidity']}%
        🌪️ Wind: {weather_data['wind']['speed']} m/s
        ☁️ Condition: {weather_data['weather'][0]['description'].title()}
        """

# Initialize service
weather_service = WeatherService()

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/weather', methods=['GET', 'POST'])
def weather():
    """Weather page"""
    if request.method == 'POST':
        city = request.form.get('city', '').strip()
        if not city:
            flash('Please enter a city name', 'error')
            return redirect(url_for('weather'))

        weather_data = weather_service.get_weather(city)

        if 'error' in weather_data:
            flash(weather_data['error'], 'error')
            return redirect(url_for('weather'))

        # Get AI analysis
        ai_analysis = weather_service.get_ai_analysis(weather_data, city)

        return render_template('weather_result.html', 
                             weather=weather_data, 
                             city=city,
                             ai_analysis=ai_analysis)

    return render_template('weather.html')

@app.route('/forecast', methods=['GET', 'POST'])
def forecast():
    """Forecast page"""
    if request.method == 'POST':
        city = request.form.get('city', '').strip()
        days = int(request.form.get('days', 7))
        # Ensure days is between 1 and 7
        days = max(1, min(7, days))

        if not city:
            flash('Please enter a city name', 'error')
            return redirect(url_for('forecast'))

        forecast_data = weather_service.get_forecast(city, days)

        if 'error' in forecast_data:
            flash(forecast_data['error'], 'error')
            return redirect(url_for('forecast'))

        return render_template('forecast_result.html', 
                             forecast=forecast_data, 
                             city=city,
                             days=days)

    return render_template('forecast.html')



@app.route('/compare', methods=['GET', 'POST'])
def compare():
    """Compare weather between cities"""
    if request.method == 'POST':
        city1 = request.form.get('city1', '').strip()
        city2 = request.form.get('city2', '').strip()

        if not city1 or not city2:
            flash('Please enter both city names', 'error')
            return redirect(url_for('compare'))

        weather1 = weather_service.get_weather(city1)
        weather2 = weather_service.get_weather(city2)

        if 'error' in weather1 or 'error' in weather2:
            flash('Error fetching weather data for one or both cities', 'error')
            return redirect(url_for('compare'))

        # Combined AI Analysis for comparison
        combined_info = f"City 1: {city1} ({weather1.get('main', {}).get('temp')}°C, {weather1.get('weather', [{}])[0].get('description')}). City 2: {city2} ({weather2.get('main', {}).get('temp')}°C, {weather2.get('weather', [{}])[0].get('description')})."
        ai_analysis = weather_service.get_ai_analysis(combined_info)

        return render_template('compare_result.html',
                             weather1=weather1,
                             weather2=weather2,
                             city1=city1,
                             city2=city2,
                             ai_analysis=ai_analysis)

    return render_template('compare.html')

@app.route('/api/weather/<city>')
def api_weather(city):
    """API endpoint for weather data"""
    weather_data = weather_service.get_weather(city)
    return jsonify(weather_data)

@app.route('/api/forecast/<city>/<int:days>')
def api_forecast(city, days):
    """API endpoint for forecast data"""
    forecast_data = weather_service.get_forecast(city, days)
    return jsonify(forecast_data)

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
