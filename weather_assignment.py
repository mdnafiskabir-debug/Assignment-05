import requests
import json

# Step 2: API URL
url = "https://wttr.in/Dhaka?format=j1"

# Step 3.2: GET request পাঠানো
response = requests.get(url)

# Step 3.3: Weather data নেওয়া
data = json.loads(response.text)

current = data["current_condition"][0]

# শহরের নাম সরাসরি Dhaka
city = "Dhaka"

# Step 3.4: তথ্যগুলো দেখানো
print("Weather Information")
print()
print("City:", city)
print("Temperature:", current["temp_C"] + "°C")
print("Weather:", current["weatherDesc"][0]["value"])
print("Humidity:", current["humidity"] + "%")
print("Wind Speed:", current["windspeedKmph"], "km/h")
