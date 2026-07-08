import requests

url = "https://api.openweathermap.org/data/2.5/weather"
params = {
    "q": "Sydney",
    "appid": "41fcefd109c8dc480378b7e5de1d19dd",
    "units": "metric"
}

response = requests.get(url, params=params)
data = response.json()

print(data["main"]["temp"])