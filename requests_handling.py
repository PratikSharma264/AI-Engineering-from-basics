import requests

response  = requests.get('https://www.google.com')
# print(response)
# print(response.status_code)
# print(response.headers)
# print(response.text) #print(response.content)

data = {
    'name' : 'Pratik',
    'age' : 22
}

try: 
    response = requests.post('https://jsonplaceholder.typicode.com/posts', json = data)
    #response = requests.post('https://example.com', json = data)  # to test the exception handling
    print(response)
    print(response.json())
    print(type(response.json()))
    print(type(data))
except requests.exceptions.RequestException as e:
    print("Request Error:", e)


