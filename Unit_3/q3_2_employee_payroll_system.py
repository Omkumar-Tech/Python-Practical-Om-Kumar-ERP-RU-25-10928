# Name    : Om Kumar
# Roll No : ERP : RU-25-10928
# Unit    : 3 - Object-Oriented Programming in Python
# Question: 3.2 - University Employee & Payroll System

"""Inheritance, method overriding and polymorphic payroll report."""


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<16}{self.department:<12}"
                f"{self.__class__.__name__:<18}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = 1.0 if self.attendance_pct >= 90 else self.attendance_pct / 100
        return self.base_salary * factor


def payroll_report(staff):
    print("\n" + "=" * 70)
    print(f"{'ID':<6}{'Name':<16}{'Dept':<12}{'Type':<18}{'Net Salary (Rs.)':>16}")
    print("=" * 70)
    total = 0
    for emp in staff:                          # polymorphism: same call, different behaviour
        pay = emp.calculate_salary()
        total += pay
        print(f"{emp.display_info()}{pay:>16,.2f}")
    print("-" * 70)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<52}{total:>16,.2f}")
    print("=" * 70)


def main():
    staff = [
        FullTimeEmployee(101, "Dr. Sharma", "Physics", 80000, 20, 10, 5000),
        FullTimeEmployee(102, "Prof. Verma", "CS", 95000, 25, 12, 8000),
        PartTimeEmployee(201, "Anita Rao", "Maths", 600, 80),
        PartTimeEmployee(202, "Karan Singh", "English", 550, 64),
        Intern(301, "Riya Jain", "CS", 12000, 95),
        Intern(302, "Aman Gupta", "Library", 10000, 72),
    ]
    payroll_report(staff)


if __name__ == "__main__":
    main()
