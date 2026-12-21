# Name: Raja Kumar Bhagat
# Erp ID: 11097
# Unit: 3
# Question Number: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<16}{self.department:<14}{self.__class__.__name__:<18}"


class FullTimeEmployee(Employee):
    HRA_RATE = 0.20
    DA_RATE = 0.10

    def __init__(self, emp_id, name, department, base_salary, bonus=0.0):
        super().__init__(emp_id, name, department, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.HRA_RATE
        da = self.base_salary * self.DA_RATE
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        return super().display_info() + f"HRA {self.HRA_RATE:.0%}, DA {self.DA_RATE:.0%}, Bonus {self.bonus:.0f}"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0.0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return super().display_info() + f"{self.hours_worked} hrs @ {self.hourly_rate}/hr"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)

    def display_info(self):
        return super().display_info() + f"Stipend {self.base_salary:.0f}, Attendance {self.attendance_pct}%"


def main():
    staff = [
        FullTimeEmployee(101, "Dr. Mehta", "Physics", 60000, bonus=5000),
        FullTimeEmployee(102, "Prof. Iyer", "Computer Sci.", 75000, bonus=8000),
        PartTimeEmployee(201, "Anita Rao", "Maths", 800, 70),
        PartTimeEmployee(202, "Karan Shah", "English", 650, 55),
        Intern(301, "Neha Verma", "Library", 12000, 92),
        Intern(302, "Rohit Jain", "Admin", 10000, 80),
    ]

    print("=" * 100)
    print("MONTHLY PAYROLL REPORT".center(100))
    print("=" * 100)
    print(f"{'ID':<6}{'Name':<16}{'Department':<14}{'Type':<18}{'Details':<32}{'Net Salary':>12}")
    print("-" * 100)
    total = 0
    for emp in staff:                        # polymorphic calls
        salary = emp.calculate_salary()
        total += salary
        info = emp.display_info()
        print(f"{info:<86}{salary:>12.2f}")
    print("-" * 100)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<86}{total:>12.2f}")


if __name__ == "__main__":
    main()
