import json
data={
    "name": "Palak",
    "age": 20,
    "city": "Bhopal"
}
with open ("student.json","w") as file:
    json.dump(data,file)

with open ("student.json","r") as file:
    detail=json.load(file)
    
print (detail["name"])
