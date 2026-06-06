import requests

city = input("Enter a city name: ")
url = f"https://wttr.in/{city}"

# We create a dictionary to disguise our script as a normal web browser
custom_headers = {
    "User-Agent": "curl/7.81.0"
}

try:
    # We pass our disguise into the headers parameter of the get request
    response = requests.get(url, headers=custom_headers)
    if response.status_code == 200:
        print("\n--- Current Weather ---")
        print(response.text.strip())
    else:
        print(f"Error: Could not find data for '{city}'.")
except requests.exceptions.RequestException:
    print("Error: Could not connect to the internet.")
