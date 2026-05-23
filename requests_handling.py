import requests

response  = requests.get('https://www.google.com')
print(response)
print(response.status_code)
print(response.headers)
print(response.text) #print(response.content)

