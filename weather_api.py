import requests

city = input("Enter a city name: ")

# 1. We change the URL parameter to ?format=j1 to ask wttr.in for raw JSON data
url = f"https://wttr.in/{city}?format=j1"

custom_headers = {
    "User-Agent": "curl/7.81.0"
}

try:
    response = requests.get(url, headers=custom_headers)
    if response.status_code == 200:
        
        # 2. Convert the raw text response into a Python dictionary
        weather_data = response.json()
        
        # 3. Dig into the JSON layers to pull out exactly what we want
        current_condition = weather_data['current_condition'][0]
        
        temp_c = current_condition['temp_C']
        humidity = current_condition['humidity']
        weather_text = current_condition['weatherDesc'][0]['value']
        
        # 4. Print our own custom formatted message!
        print(f"\n--- Custom Weather Report for {city.title()} ---")
        print(f"Condition:  {weather_text}")
        print(f"Temperature: {temp_c}°C")
        print(f"Humidity:    {humidity}%")
        
    else:
        print(f"Error: Could not find data for '{city}'.")
except requests.exceptions.RequestException:
    print("Error: Could not connect to the internet.")
