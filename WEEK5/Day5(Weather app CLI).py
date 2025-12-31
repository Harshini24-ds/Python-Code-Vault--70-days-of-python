#weather cli app
import requests
import json

city = input("Enter city name: ")
api_key = "3435a53e52188e6691d01363cc7a14ea"
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response = requests.get(url)

# Convert to dictionary
data = response.json()

# Error handling
if response.status_code == 200:
    print(f"\n📍 Weather in {data['name']}")
    print(f"🌡️ Temperature: {data['main']['temp']}°C")
    print(f"📋 Description: {data['weather'][0]['description'].title()}")
    print(f"💧 Humidity: {data['main']['humidity']}%")
    print(f"🌬️ Wind Speed: {data['wind']['speed']} m/s")
else:
    print("❌ City not found or API error!")
