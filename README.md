<<<<<<< HEAD
# WeatherNow - Real-Time Weather Dashboard 🌤️

A beautiful, beginner-friendly Flask web application that provides real-time weather data for any city worldwide. Built with Flask, OpenWeatherMap API, and modern CSS.

## Features ✨

- **Real-time Weather Data**: Get current weather conditions for any city
- **Beautiful UI**: Modern, responsive design with smooth animations
- **Error Handling**: Graceful error handling for invalid cities
- **Mobile Responsive**: Works perfectly on all device sizes
- **Easy to Use**: Simple search interface with example cities
- **Secure**: API key stored in environment variables

## What You'll Learn 🎓

- Flask web framework basics
- API integration with OpenWeatherMap
- HTML templating with Jinja2
- CSS styling and responsive design
- Error handling and user feedback
- Environment variable management
- Form handling and data processing

## Project Structure 📁

```
weathernow/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables (API key)
├── templates/
│   ├── index.html        # Home page with search form
│   └── result.html       # Weather results page
├── static/
│   └── style.css         # CSS styling
└── README.md             # This file
```

## Setup Instructions 🚀

### 1. Get an API Key

1. Visit [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Navigate to "API Keys" in your account dashboard
4. Copy your API key

### 2. Install Dependencies

```bash
# Navigate to the project directory
cd /Users/mac/Documents/WeatherNow

# Install required packages
pip install -r requirements.txt
```

### 3. Configure Environment

1. Open the `.env` file
2. Replace `your_api_key_here` with your actual OpenWeatherMap API key:

```env
OPENWEATHER_API_KEY=your_actual_api_key_here
```

### 4. Run the Application

```bash
python app.py
```

The app will be available at: `http://127.0.0.1:5000`

## How It Works 🔄

### Data Flow

1. **User Input**: User enters a city name in the search form
2. **Flask Processing**: Flask receives the form data via POST request
3. **API Request**: Flask sends a request to OpenWeatherMap API
4. **Data Processing**: API response is parsed and formatted
5. **Template Rendering**: Weather data is passed to HTML template
6. **User Display**: Formatted weather information is shown to user

### Key Components

#### Flask Routes

- **`/` (GET)**: Displays the search form
- **`/weather` (POST)**: Processes city search and shows results

#### API Integration

- Uses OpenWeatherMap's Current Weather API
- Handles API errors gracefully
- Formats temperature in Celsius
- Extracts key weather metrics

#### Error Handling

- Invalid city names
- API connection issues
- Missing API key
- Malformed API responses

## Code Walkthrough 📖

### app.py - Main Application

```python
# Key functions:
- get_weather_data(city_name): Fetches data from OpenWeatherMap API
- extract_weather_info(weather_data): Formats API response
- index(): Home page route
- weather(): Results page route
```

### Templates

#### index.html
- Search form with city input
- Example cities for quick testing
- Features showcase
- Flash message display

#### result.html
- Weather data display
- Responsive card layout
- Back to search functionality
- Real-time timestamp

### style.css
- Modern gradient backgrounds
- Responsive grid layouts
- Smooth animations and transitions
- Mobile-first design approach

## API Data Structure 📊

The OpenWeatherMap API returns JSON data like this:

```json
{
  "name": "London",
  "sys": {"country": "GB"},
  "main": {
    "temp": 15.5,
    "feels_like": 14.2,
    "humidity": 78,
    "pressure": 1013
  },
  "weather": [{
    "description": "clear sky",
    "icon": "01d"
  }],
  "wind": {"speed": 3.2}
}
```

## Customization Ideas 🎨

- Add more weather metrics (UV index, visibility, etc.)
- Implement weather forecasts (5-day, hourly)
- Add city suggestions/autocomplete
- Include weather maps
- Add temperature unit conversion (Celsius/Fahrenheit)
- Implement user preferences and favorites
- Add weather alerts and notifications

## Troubleshooting 🔧

### Common Issues

1. **API Key Error**: Make sure your API key is correctly set in `.env`
2. **City Not Found**: Check spelling and try different city names
3. **Connection Issues**: Verify internet connection and API status
4. **Port Already in Use**: Change port in `app.py` if 5000 is occupied

### Debug Mode

The app runs in debug mode by default. To disable:

```python
app.run(debug=False, host='127.0.0.1', port=5000)
```

## Next Steps 🎯

1. **Deploy to Cloud**: Try deploying to Heroku, Railway, or Vercel
2. **Add Database**: Store user searches and preferences
3. **Implement Caching**: Cache API responses to reduce API calls
4. **Add Tests**: Write unit tests for your functions
5. **Enhance UI**: Add more interactive features and animations

## Learning Resources 📚

- [Flask Documentation](https://flask.palletsprojects.com/)
- [OpenWeatherMap API Docs](https://openweathermap.org/api)
- [Jinja2 Template Engine](https://jinja.palletsprojects.com/)
- [CSS Grid and Flexbox](https://css-tricks.com/snippets/css/complete-guide-grid/)

## License 📄

This project is open source and available under the MIT License.

---

**Happy Coding!** 🚀 If you have any questions or need help, feel free to ask!
=======
# WeatherNow
Real-time weather dashboard built with Flask - Get current weather conditions for any city with a modern, responsive UI.
>>>>>>> 44348aabf8b995b7c99180a5cb3116583216bd43
