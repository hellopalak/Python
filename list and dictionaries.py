# pupils=["Palak", 20, "Bhopal"]
# details=["Name", "Age", "City"]
# students={
#     detail: pupil
#     for detail, pupil in zip(details,pupils)
# }
# print (students)

# conditional filtering
# students = {
#     "Aman": 85,
#     "Riya": 92,
#     "Sam": 35,
#     "Raj": 20
# }
# passed={
#     name: marks
#     for name, marks in students.items()
#     if marks>=40
    
# }
# print (passed)

# conditonal expression
# marks =[20,40,60,25]
# result=[
#     "Pass" if mark>=30 else "Fail"
#     for mark in marks
# ]
# print (result)

# checkpoint 2 question
data = [
    {"name": "Aman", "age": 20},
    {"name": "Riya", "age": 17},
    {"name": "Sam", "age": 22},
    {"name": "Raj", "age": 16}
]
result = [
    person["name"]
    for person in data
    if person["age"] >18
]
ages= [
    person["age"]
    for person in data if person["age"]<18
]
print (result)
print (ages)