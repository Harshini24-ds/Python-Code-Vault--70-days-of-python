#json api fetcher
import json
import requests
url= "https://jsonplaceholder.typicode.com/posts"
response=requests.get(url) #getting from the url as json
inp=response.json() #converting json string to python list of dictionaries
for i in inp[:5]:
    print(i)