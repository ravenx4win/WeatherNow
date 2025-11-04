"""
WeatherNow - Real-Time Weather Dashboard
A Flask web application that fetches and displays weather data for any city.
"""

import os
import requests
from flask import Flask, render_template, request, flash, redirect, url_for
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


# Initialize Flask app
app = Flask(__name__)
# Gets secret key from the .env file
app.secret_key = os.getenv('SECRET_KEY')

# Get API key from environment variables
API_KEY = os.getenv('OPENWEATHER_API_KEY')
BASE_URL = os.getenv('BASE_URL')


def get_weather_data(city_name):
    """
    Fetch weather data from OpenWeatherMap API for the given city.
    
    Args:
        city_name (str): Name of the city to get weather for
        
    Returns:
        dict: Weather data if successful, None if error
    """
    try:
        # API parameters
        params = {
            'q': city_name,
            'appid': API_KEY,
            'units': 'metric'  # Get temperature in Celsius
        }
        
        # Make API request
        response = requests.get(BASE_URL, params=params, timeout=10)
        
        # Check if request was successful
        if response.status_code == 200:
            data = response.json()
            return data
        else:
            print(f"API Error: {response.status_code}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

def extract_weather_info(weather_data):
    """
    Extract and format weather information from API response.
    
    Args:
        weather_data (dict): Raw weather data from API
        
    Returns:
        dict: Formatted weather information
    """
    try:
        weather_info = {
            'city': weather_data['name'],
            'country': weather_data['sys']['country'],
            'temperature': round(weather_data['main']['temp']),
            'description': weather_data['weather'][0]['description'].title(),
            'humidity': weather_data['main']['humidity'],
            'wind_speed': weather_data['wind']['speed'],
            'icon': weather_data['weather'][0]['icon'],
            'feels_like': round(weather_data['main']['feels_like']),
            'pressure': weather_data['main']['pressure']
        }
        return weather_info
    except KeyError as e:
        print(f"Error extracting weather data: {e}")
        return None

@app.route('/')
def index():
    """
    Home page route - displays the weather search form.
    """
    return render_template('index.html')

@app.route('/weather', methods=['POST'])
def weather():
    """
    Weather results route - processes city search and displays weather data.
    """
    # Get city name from form
    city = request.form.get('city', '').strip()
    
    # Validate input
    if not city:
        flash('Please enter a city name!', 'error')
        return redirect(url_for('index'))
    
    # Check if API key is configured
    if not API_KEY or API_KEY == 'your_api_key_here':
        flash('API key not configured. Please check your .env file.', 'error')
        return redirect(url_for('index'))
    
    # Get weather data from API
    weather_data = get_weather_data(city)
    
    if weather_data is None:
        flash(f'City "{city}" not found. Please check the spelling and try again.', 'error')
        return redirect(url_for('index'))
    
    # Extract and format weather information
    weather_info = extract_weather_info(weather_data)
    
    if weather_info is None:
        flash('Error processing weather data. Please try again.', 'error')
        return redirect(url_for('index'))
    
    # Display weather results
    return render_template('result.html', weather=weather_info)

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return render_template('index.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    flash('An internal error occurred. Please try again.', 'error')
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Check if API key is configured
    if not API_KEY or API_KEY == 'your_api_key_here':
        print("⚠️  WARNING: API key not configured!")
        print("Please add your OpenWeatherMap API key to the .env file")
        print("Get a free API key at: https://openweathermap.org/api")
    
    # Run the Flask app
    app.run(debug=True, host='127.0.0.1', port=5000)
