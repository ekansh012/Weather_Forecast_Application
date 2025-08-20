# Weather Forecast Desktop App

A simple and elegant 3-day weather forecast desktop application built with Python and Tkinter.

![Weather App Demo](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Features

* 🌤️  **3-Day Weather Forecast** : Get detailed weather information for the next 3 days
* 🌍  **Global City Search** : Search for weather in any city worldwide
* 🕒  **Local Time Display** : Shows current local time for the searched location
* 🖥️  **User-Friendly GUI** : Clean and intuitive interface built with Tkinter
* 📍  **Geocoding Support** : Automatic location detection using city names

## Requirements

* Python 3.7 or higher
* Internet connection for API calls

## Dependencies

```
tkinter (usually comes with Python)
geopy
timezonefinder
requests
pytz
```

## Installation

1. Clone this repository:

```bash
git clone https://github.com/yourusername/Weather_Forecast_Application.git
cd weather-forecast-app
```

2. Install required dependencies:

```bash
pip install -r requirements.txt
```

3. Get your free API key from [OpenWeatherMap](https://openweathermap.org/api):
   * Sign up for a free account
   * Go to API keys section
   * Copy your API key
4. Update the API key in `weather_app.py`:

```python
API_KEY = "your_actual_api_key_here"
```

5. Make sure you have the required image files in the same directory:
   * `Copy of search.png`
   * `Copy of search_icon.png`
   * `Copy of logo.png`
   * `Copy of box.png`

## Usage

1. Run the application:

```bash
python weather_app.py
```

2. Enter a city name in the search box
3. Click the search button or press Enter
4. View the 3-day weather forecast with temperatures and conditions

## How It Works

1. **Geocoding** : Uses Geopy to convert city names to coordinates
2. **Timezone Detection** : Automatically detects the local timezone of the searched city
3. **Weather API** : Fetches weather data from OpenWeatherMap's One Call API
4. **GUI Display** : Shows formatted weather information in an easy-to-read interface

## API Reference

This application uses the [OpenWeatherMap One Call API](https://openweathermap.org/api/one-call-api) to fetch weather data.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](https://claude.ai/chat/LICENSE) file for details.

## Acknowledgments

* [OpenWeatherMap](https://openweathermap.org/) for providing the weather API
* [Geopy](https://geopy.readthedocs.io/) for geocoding functionality
* [TimezoneFinder](https://github.com/jannikmi/timezonefinder) for timezone detection

⭐ Don't forget to give the project a star if you found it helpful!
