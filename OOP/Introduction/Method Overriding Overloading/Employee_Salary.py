# Practical Project: Employee Salary System
class Employee:

    def __init__(self, name):
        self.name = name

    def calculate_salary(self):
        return 0


class FullTimeEmployee(Employee):

    def __init__(self, name, monthly_salary):
        super().__init__(name)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary


class PartTimeEmployee(Employee):

    def __init__(self, name, hours, rate):
        super().__init__(name)
        self.hours = hours
        self.rate = rate

    def calculate_salary(self):
        return self.hours * self.rate


employees = [
    FullTimeEmployee("Rahul", 30000),
    PartTimeEmployee("Amit", 80, 200)
]

for employee in employees:
    print("Employee:", employee.name)
    print("Salary:", employee.calculate_salary())
    print()