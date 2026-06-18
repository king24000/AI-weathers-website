
import requests
import json

def test_ensemble():
    lat, lon = 51.5074, -0.1278 # London
    url = "https://ensemble-api.open-meteo.com/v1/ensemble"
    params = {
        'latitude': lat,
        'longitude': lon,
        'daily': 'weather_code,temperature_2m_max,temperature_2m_min',
        'timezone': 'auto',
        'models': 'icon_seamless',
        'forecast_days': 7
    }
    
    print(f"Testing URL: {url}")
    try:
        resp = requests.get(url, params=params, timeout=15)
        print(f"Status: {resp.status_code}")
        if resp.status_code == 200:
            data = resp.json()
            print("Keys found:", data.keys())
            if 'daily' in data:
                print("Daily keys:", data['daily'].keys())
                print("Samples:", data['daily']['temperature_2m_max'][:3])
            else:
                print("DATA ERROR: 'daily' key missing in response.")
        else:
            print(f"SERVER ERROR: {resp.text}")
    except Exception as e:
        print(f"REQUEST FAILED: {str(e)}")

if __name__ == "__main__":
    test_ensemble()
