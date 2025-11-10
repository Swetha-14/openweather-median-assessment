import requests


#OpenWeather API Configuration
API_KEY = "239692f2b93dbef1ad04be7486f2543b"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_city_weather(city_name):
    try:
        params = {
            'q': city_name,
            'appid': API_KEY,
            'units': 'imperial'
        }
        response = requests.get(BASE_URL, params=params)
        
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            print(f"Error: '{city_name}' not found.")
        else:
            print(f"{response.status_code} -- Unable to fetch weather data")
        
    except requests.exceptions.RequestException as e:
        print(f"Network error occured - {e}")
        return None
    
    
def display_weather(data):
    if data:
        city = data['name']
        country = data['sys']['country']
        temp = data['main']['temp']
        feels_like = data['main']['feels_like']
        temp_min = data['main']['temp_min']
        temp_max = data['main']['temp_max']
        humidity = data['main']['humidity']
        pressure = data['main']['pressure']
        description = data['weather'][0]['description']
        wind_speed = data['wind']['speed']
        
        print(f"Weather Report for {city}, {country}:")
        print(f"Temperature: {temp} F (Feels like {feels_like} F)")
        print(f"Today's range: {temp_min} F to {temp_max} F")
        print(f"Conditions: {description}")
        print(f"Humidity: {humidity}%")
        print(f"Wind Speed: {wind_speed}m/s")
        print(f"Atmospheric pressure: {pressure}")
        
        
        



if __name__ == "__main__":
    weather_data = get_city_weather("London")
    if weather_data:
        display_weather(weather_data)