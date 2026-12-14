import csv
try:
    with open ("students.csv","r",newline="") as file:
        reader=csv.DictReader(file)
        
        for row in reader:
            try:
                age=int(row["Age"])
                print (row["Name"],age,row["City"])
            except ValueError:
                print("Invalid age for:",row["Name"],". Skipping record.")
                
except FileNotFoundError:
    print ("This file does not exist.")
    