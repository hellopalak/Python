# students = [
#     {"name": "Aman", "age": 20, "marks": 85},
#     {"name": "Riya", "age": 17, "marks": 92},
#     {"name": "", "age": 21, "marks": 45},
#     {"name": "Sam", "age": 22, "marks": 120}
# ]

# def validate_age(age):
#     if not isinstance(age,int):
#         return False
#     if age<=0:
#         return False
    
#     return True

# def validate_marks(marks):
#     if not isinstance(marks,(int,float)):
#         return False
#     if marks<0 or marks>100:
#         return False
    
#     return True

# def validate_name(name):
#     if not isinstance(name,str):
#         return False
#     if not name.strip():
#         return False
#     return True

# def data_validate(students):
#     if not validate_age(students.get("age")):
#         return False
#     if not validate_marks(students.get("marks")):
#         return False
#     if not validate_name(students.get("name")):
#         return False
#     return True

# print(data_validate({"name": "Aman", "marks": 85, "age": 2}))
# print(data_validate({"name": "", "marks": 85, "age":0}))
# print(data_validate({"name": "Sam", "marks": 120, "age":78}))

# checkpoint 3 question
# def validate_age(age):
#     if not isinstance(age,int):
#         return False
#     if age<18 or age>60:
#         return False
#     return True

# print(validate_age(20))    # True
# print(validate_age(15))    # False
# print(validate_age(65))    # False
# print(validate_age("20"))  # False