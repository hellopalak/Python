class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def display(self):
        print("Employee name:",self.name)
        print ("Employee salary:",self.salary)
        
class Developer(Employee):
    def __init__(self,name,salary,language):
        super().__init__(name,salary)
        self.language=language
    def display(self):
        super().display()
        print("Programming Language:",self.language)
        