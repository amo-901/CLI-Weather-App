import requests
import json

url = "https://api.openweathermap.org/data/2.5/weather" # this is the endpoint link
params = { #the params is necessary because it will append these items to the end of the endpoint link, to look up the info
    "q": "Sydney",
    "appid": "41fcefd109c8dc480378b7e5de1d19dd",
    "units": "metric"
}
# the end link will look like this "https://api.openweathermap.org/data/2.5/weather?q=Sydney&appid=yourkey&units=metric"

response = requests.get(url, params=params) # creating a response variable, and then using the method inside of the requests package and passing in the url and params
# if there are no params, which is the case for some APIs, then it  would just be url
data = response.json() #json is basically a big dictionary of data, and that dictionary will be put into the data variable. it has a bunch of nested dictionaries. 

print(json.dumps(data, indent=4)) #a handy method from the json package that allows easy printing 
print(data["main"]["temp"]) #this is saying: "within data, head to the main key. then head to the temp key and print out the value. its basically the .get() method.