# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 3 | Question: 3.2
"""Employee payroll using inheritance, overriding and polymorphism."""

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name, self.department = emp_id, name, department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id} | {self.name} | {self.department}"

class FullTimeEmployee(Employee):
    def __init__(self, *args, hra=0, da=0, bonus=0):
        super().__init__(*args)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        if not 0 <= attendance_factor <= 1: raise ValueError("Attendance factor must be 0..1.")
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

def main():
    employees = [
        FullTimeEmployee("E101", "Asha", "Engineering", 40000, hra=8000, da=4000, bonus=5000),
        PartTimeEmployee("E102", "Ravi", "Support", 0, 350, 60),
        Intern("E103", "Meera", "Data", 0, 12000, 0.90),
    ]
    print("MONTHLY PAYROLL")
    total = 0
    for employee in employees:
        salary = employee.calculate_salary()
        total += salary
        print(employee.display_info(), f"| Salary: ₹{salary:,.2f}")
    print(f"Total monthly expenditure: ₹{total:,.2f}")

if __name__ == "__main__":
    main()
