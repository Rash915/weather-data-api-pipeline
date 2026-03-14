import requests
import pandas as pd

API_KEY = "d2acc3eae6e101a6b56d3a699780ee10"
city = "Chennai"

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url)
    response.raise_for_status()

    data = response.json()
    print(data)

    # create dataframe
    df = pd.json_normalize(data)

    # select columns
    df = df[['name', 'main.temp', 'main.humidity']]

    # save csv
    df.to_csv("weather_data.csv", index=False)

    print("Weather data saved successfully")

except Exception as e:
    print("API ERROR:", e)
