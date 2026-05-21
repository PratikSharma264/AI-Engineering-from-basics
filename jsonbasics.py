import json
student = {
    'name' : 'Pratik',
    'age' : 22,
    'course' : 'BCE'
}

json_string = json.dumps(student)
print("Dict->Json",json_string)
print(type(json_string))

dict = json.loads(json_string)
print("Json->Dict",dict)
print(type(dict))



with open('student.json','w') as f:
    #json.dump(student, f)
    json.dump(student , f , indent = 4)
print("Json file Student.Json created.")

try:
    with open('student.json','r') as f:
        data = json.load(f)
    print("Json file data:",data)
    print('Age:',data['age'])
except FileNotFoundError:
    print("File not Found.")



data = {
    "customer": {
        "name": "Ram",
        "address": "Kathmandu"
    },
    "products": [
        {
            "name": "Book",
            "price": 100
        },
        {
            "name": "Pen",
            "price": 20
        }
    ]
}

print("Customer Name:",data['customer']['name'])
print("Product 1 Name:",data['products'][0]['name'])
data['products'][0]['price'] = 150
print(data)



