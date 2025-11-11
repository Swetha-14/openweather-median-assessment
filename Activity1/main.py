from dotenv import load_dotenv
import requests
import sys
import os

#OpenWeather API Configuration

load_dotenv()
API_KEY = os.getenv("API_KEY")
BASE_URL =  os.getenv("BASE_URL")

favorite_cities = []

# Fetch weather data from openweather api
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
        print(f"Network error occurred - {e}")
        return None
    
# Display weather in a clean format
def display_weather(data):
    if data:
        try:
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
            print(f"Wind Speed: {wind_speed} mph")
            print(f"Atmospheric pressure: {pressure}")
        except KeyError as e:
            print(f"Missing fields in API response - {e}") 
            return
        

# Search for weather by city
def search_weather():
    
    city_name = input("Enter city name: ").strip()
    
    if not city_name:
        print("City cannot be empty")
        return
        
    data = get_city_weather(city_name)
    if data:
        display_weather(data)
        
#  List favorite cities
def list_favorites():
    if not favorite_cities:
        print("You have no favorite cities")
        return
        
    print(f"Your favorite cities {len(favorite_cities)}/3:")
    for idx, city in enumerate(favorite_cities):
        print(f"\n{idx + 1}. {city}")
        weather_data = get_city_weather(city)
        if weather_data:
            display_weather(weather_data)
        else:
            print(f"Unable to fetch weather data for {city}")
        
# Add city to favorites
def add_to_favorites():
    if len(favorite_cities) >= 3:
        print("You already have 3 cities, Remove before adding a new one")
        return
    
    city_name = input('Enter city name to add to favorites: ').strip()
    
    if not city_name:
        print("Error: City name cannot be empty")
        return 
    
    if city_name.lower() in [city.lower() for city in favorite_cities]:
        print("Error: City is already in your favorites list")
        return
    
    city_data = get_city_weather(city_name)
    
    if city_data:
        favorite_cities.append(city_data['name'])
        print(f"{city_name} has been added to favorites")
        print(f"You now have {len(favorite_cities)}/3 favorite cities")
        
# Remove city from favorites
def remove_from_favorites():
    
    if not favorite_cities:
        print("You have no favorites to remove")
        return
        
    print("Your favorite cities:")
    for idx, value in enumerate(favorite_cities):
        print(f"{idx + 1} - {value}")
        
    try:
        city_no = int(input("Enter the number of the city to remove: ").strip())
        
        if city_no >= 1 and city_no <= len(favorite_cities):
            removed_city = favorite_cities.pop(city_no - 1)
            print(f"{removed_city} has been removed from favorites")
            print(f"You now have {len(favorite_cities)}/3 favorite cities")
        
        else:
            print("Invalid city number")
    except ValueError:
        print("Enter a valid number")
        
def display_menu():
    print("\n -----Weather CLI Menu-----")
    print("1. Search for weather by city")
    print("2. Add city to favorites")
    print("3. Remove city from favorites")
    print("4. List favorite cities")
    print("5. Exit")
    
    
def main():
    print("Welcome to Weather Report!")
    print("Track live weather for your favorite cities!!")
    
    while True:
        print("\n")
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()
        
        match choice:
            case "1":
                search_weather()
            case "2":
                add_to_favorites()
            case "3":
                remove_from_favorites()
            case "4":
                list_favorites()
            case "5":
                print("Thank you! Have a great day ahead!")
                sys.exit(0)
            case _:
                 print("Invalid choice. Please enter a number between 1 and 5")
        
if __name__ == "__main__":
    main()