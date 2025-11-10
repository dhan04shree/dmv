import requests
import random
import time

API_KEY = ""

while True:
    temperature = round(random.uniform(20, 35), 2)
    humidity = round(random.uniform(40, 80), 2)

    # ThingSpeak update URL
    url = f"https://api.thingspeak.com/update?api_key={API_KEY}&field1={temperature}&field2={humidity}"

    # Send data
    response = requests.get(url)
    if response.status_code == 200:
        print(f"Data sent -> Temp: {temperature} °C, Humidity: {humidity}%")
    else:
        print("Failed to send data")

    time.sleep(5)  # wait 15 sec (ThingSpeak limit)
