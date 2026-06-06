import requests
import time

# 1. The public API endpoint that serves a random programming joke
url = "https://official-joke-api.appspot.com/jokes/programming/random"

try:
    # 2. Fetch data from the joke server
    response = requests.get(url)
    
    if response.status_code == 200:
        # 3. Convert the response string into a Python list/dictionary structure
        joke_data = response.json()
        
        # 4. The API returns a list containing one dictionary, so we grab index 0
        setup = joke_data[0]['setup']
        punchline = joke_data[0]['punchline']
        
        # 5. Print out the joke with a theatrical pause before the punchline!
        print("\n--- Here is your programming joke ---")
        print(f"Question: {setup}")
        
        print("\nThinking...")
        time.sleep(3)  # Pauses execution for 3 seconds for comedic timing
        
        print(f"Answer:   {punchline}\n")
    else:
        print("Error: Could not retrieve a joke from the server.")
        
except requests.exceptions.RequestException:
    print("Error: Could not connect to the joke server.")
