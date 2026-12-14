import csv, json
valid=[]
try:
    with open ("students.csv","r",newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                age=int(row["Age"])
                
            except ValueError:
                print (f"Invalid age for {row["Name"]}.","Skipping record.")
                continue
            try:
                marks=int(row["Marks"])
            except ValueError:
                print (f"Invalid marks for {row["Name"]}.", "Skipping record.")
                continue
            valid.append(
                {"Name": row["Name"],
                 "Age": age,
                 "City": row["City"],
                 "Marks": marks
                }
            )
            
    
    with open("valid_students.json","w") as file:
        json.dump(valid,file,indent=4)
    with open("valid_students.json","r") as file:
        loaded=json.load(file)
        
    print(len(loaded))
    print ("Valid student records:")
    print(loaded)
    
except FileNotFoundError:
    print ("This file does not exist")