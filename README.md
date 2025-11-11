# Coding Assessment - Weather CLI & Median Finder

This repository contains solutions for a two-part coding assessment.


## Activity 1: Weather CLI Application

A command-line application for tracking weather information using the OpenWeather API.

### Features
- Search weather by city name
- Add up to 3 favorite cities
- Remove cities from favorites
- View all favorites with current weather

### Setup & Installation

1. Install dependencies:
```bash
cd Activity1 
pip install -r requirements.txt
```

2. Create a `.env` file with your API key:
```
API_KEY=your_openweather_api_key
BASE_URL=https://api.openweathermap.org/data/2.5/weather
```

3. Run the application:
```bash
python main.py
```

### Technologies Used
- Python 3.x
- OpenWeather API
- requests library
- python-dotenv

---

## Activity 2: Median Finder with Sorting

Programs that sort an array and calculate its median value.

### Python Implementation (Merge Sort)
- **Algorithm**: Merge Sort (O(n log n))
- **Features**: User input, displays sorted array and median

**Run:**
```bash
cd Activity2
python median.py
```

### C Implementation (Insertion Sort)
- **Algorithm**: Insertion Sort (O(n²))
- **Features**: Predefined test cases with comprehensive output

**Compile & Run:**
```bash
cd Activity2
gcc median.c -o median
./median
```

---
