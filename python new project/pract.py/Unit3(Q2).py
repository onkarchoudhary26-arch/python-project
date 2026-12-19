#University Employee & Payroll System
#Inheritance, Method Overriding & Polymorphism

# Base Class
class Employee:
    def __init__(self, name, department, base_salary):
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary


# Full Time Employee
class FullTimeEmployee(Employee):
    def __init__(self, name, department, base_salary, hra, da, bonus):
        super().__init__(name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


# Part Time Employee
class PartTimeEmployee(Employee):
    def __init__(self, name, department, hourly_rate, hours):
        super().__init__(name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


# Intern
class Intern(Employee):
    def __init__(self, name, department, stipend, attendance):
        super().__init__(name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100


# Employee Objects
employees = [
    FullTimeEmployee("Rahul", "IT", 30000, 5000, 3000, 2000),
    PartTimeEmployee("Priya", "HR", 500, 40),
    Intern("Aman", "IT", 10000, 80),
    FullTimeEmployee("Neha", "Finance", 40000, 6000, 4000, 3000)
]


# Monthly Payroll Report
print("===== MONTHLY PAYROLL REPORT =====")

total_expenditure = 0

for emp in employees:
    salary = emp.calculate_salary()

    print("\nName:", emp.name)
    print("Department:", emp.department)
    print("Employee Type:", type(emp).__name__)
    print("Salary: Rs.", salary)

    total_expenditure += salary

print("\n==============================")
print("Total Employees:", len(employees))
print("Total Expenditure: Rs.", total_expenditure)
print("==============================")