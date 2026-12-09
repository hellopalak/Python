dataset = [
    {"name": "Aman", "age": 20, "marks": 85},
    {"name": "Riya", "age": 17, "marks": 92},
    {"name": "", "age": 21, "marks": 45},
    {"name": "Sam", "age": 22, "marks": 120},
    {"name": "Raj", "age": "25", "marks": 75},
    {"name": "Neha", "age": 19, "marks": 88},
    {"age": 20, "marks": 90},
    {"name": "Karan", "age": 25, "marks": 95}
]
def validate_name(name):
    if not isinstance(name,str):
        return False
    if not name.strip():
        return False
    return True

def validate_age(age):
    if not type(age)==int:
        return False
    if age<18 or age>60:
        return False
    return True

def validate_marks(marks):
    if type(marks) not in (int,float):
        return False
    if marks<0 or marks>100:
        return False
    
    return True

def validate_row(row):
    if not type(row)==dict:
        return False
    if not validate_age(row.get("age")):
        return False
    if not validate_marks(row.get("marks")):
        return False
    if not validate_name(row.get("name")):
        return False
    return True

def validate_dataset(dataset):
    valid=[]
    invalid=[]
    
    for row in dataset:
        if validate_row(row):
            valid.append(row)
        else:
            invalid.append(row)
            
    return valid,invalid
               
       
    
valid, invalid = validate_dataset(dataset)
valid_names=[
    person["name"]
    for person in valid
]

print(len(valid))
print(len(invalid))
print (valid_names)