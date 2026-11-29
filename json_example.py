import json

data = json.loads('[{"data": "Илья", "age": 41, "is_student": false}]')
# print(data, type(data), type(data[0]))

data = json.dumps(data, indent=4)
print(data, type(data))

with open("json_example.json", "r") as file:
    data = json.load(file)
    print(data)

with open("data.jason", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4, ensure_ascii=False)