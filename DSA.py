import json
import os
class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = int(emp_id)
        self.name = name
        self.department = department
        self.salary = float(salary)
        self.next = None
    def display(self):
        print(self.emp_id, self.name, self.department, self.salary)
class EmployeeManagementSystem:
    def __init__(self):
        self.head = None
        self.employee_hash = {}
        self.filename = "employees.json"
    def add_employee(self):
        try:
            emp_id = int(input("Enter Employee ID: "))
            if emp_id <= 0 or emp_id in self.employee_hash:
                print("Invalid or duplicate ID")
                return
            name = input("Enter Name: ").strip()
            department = input("Enter Department: ").strip()
            salary = float(input("Enter Salary: "))
            if not name or not department or salary < 0:
                print("Invalid details")
                return
            employee = Employee(emp_id, name, department, salary)
            if self.head is None:
                self.head = employee
            else:
                current = self.head
                while current.next:
                    current = current.next
                current.next = employee
            self.employee_hash[emp_id] = employee
            print("Employee added successfully")
        except ValueError:
            print("Invalid input")
    def display_employees(self):
        if self.head is None:
            print("No employees found")
            return
        print("\nID   Name   Department   Salary")
        current = self.head
        while current:
            current.display()
            current = current.next
    def search_employee(self):
        try:
            emp_id = int(input("Enter Employee ID: "))
            employee = self.employee_hash.get(emp_id)
            if employee:
                employee.display()
            else:
                print("Employee not found")
        except ValueError:
            print("Invalid ID")
    def update_employee(self):
        try:
            emp_id = int(input("Enter Employee ID: "))
            employee = self.employee_hash.get(emp_id)
            if employee is None:
                print("Employee not found")
                return
            name = input("Enter New Name: ").strip()
            department = input("Enter New Department: ").strip()
            salary = float(input("Enter New Salary: "))
            if not name or not department or salary < 0:
                print("Invalid details")
                return
            employee.name = name
            employee.department = department
            employee.salary = salary
            print("Employee updated successfully")
        except ValueError:
            print("Invalid input")
    def delete_employee(self):
        try:
            emp_id = int(input("Enter Employee ID: "))
            if emp_id not in self.employee_hash:
                print("Employee not found")
                return
            current = self.head
            previous = None
            while current:
                if current.emp_id == emp_id:
                    if previous is None:
                        self.head = current.next
                    else:
                        previous.next = current.next
                    del self.employee_hash[emp_id]
                    print("Employee deleted successfully")
                    return
                previous = current
                current = current.next
        except ValueError:
            print("Invalid ID")
    def sort_employees(self):
        if self.head is None:
            print("No employees found")
            return
        employees = []
        current = self.head
        while current:
            employees.append(current)
            current = current.next
        print("1. Sort by ID")
        print("2. Sort by Name")
        print("3. Sort by Salary")
        choice = input("Enter choice: ")
        if choice == "1":
            employees.sort(key=lambda e: e.emp_id)
        elif choice == "2":
            employees.sort(key=lambda e: e.name.lower())
        elif choice == "3":
            employees.sort(key=lambda e: e.salary)
        else:
            print("Invalid choice")
            return
        for employee in employees:
            employee.display()
    def average_salary(self):
        if not self.employee_hash:
            print("No employees found")
            return
        total = sum(e.salary for e in self.employee_hash.values())
        print("Average Salary:", round(total / len(self.employee_hash), 2))
    def highest_salary(self):
        if not self.employee_hash:
            print("No employees found")
            return
        employee = max(
            self.employee_hash.values(),
            key=lambda e: e.salary
        )
        print("Highest Paid Employee:")
        employee.display()
    def save_to_file(self):
        employees = []
        current = self.head
        while current:
            employees.append({
                "emp_id": current.emp_id,
                "name": current.name,
                "department": current.department,
                "salary": current.salary
            })
            current = current.next
        try:
            with open(self.filename, "w") as file:
                json.dump(employees, file, indent=4)
            print("Records saved")
        except OSError:
            print("Error saving records")
    def load_from_file(self):
        if not os.path.exists(self.filename):
            return
        try:
            with open(self.filename, "r") as file:
                employees = json.load(file)
            for data in employees:
                emp_id = int(data["emp_id"])
                if emp_id in self.employee_hash:
                    continue
                employee = Employee(
                    emp_id,
                    data["name"],
                    data["department"],
                    data["salary"]
                )
                if self.head is None:
                    self.head = employee
                else:
                    current = self.head
                    while current.next:
                        current = current.next
                    current.next = employee
                self.employee_hash[emp_id] = employee
        except (OSError, ValueError, KeyError, json.JSONDecodeError):
            print("Error loading records")
    def menu(self):
        self.load_from_file()
        while True:
            print("\nEMPLOYEE MANAGEMENT SYSTEM")
            print("1. Add Employee")
            print("2. Display Employees")
            print("3. Search Employee")
            print("4. Update Employee")
            print("5. Delete Employee")
            print("6. Sort Employees")
            print("7. Average Salary")
            print("8. Highest Paid Employee")
            print("9. Save Records")
            print("10. Exit")
            choice = input("Enter choice: ")
            if choice == "1":
                self.add_employee()
            elif choice == "2":
                self.display_employees()
            elif choice == "3":
                self.search_employee()
            elif choice == "4":
                self.update_employee()
            elif choice == "5":
                self.delete_employee()
            elif choice == "6":
                self.sort_employees()
            elif choice == "7":
                self.average_salary()
            elif choice == "8":
                self.highest_salary()
            elif choice == "9":
                self.save_to_file()
            elif choice == "10":
                self.save_to_file()
                print("Thank you")
                break
            else:
                print("Invalid choice")
if __name__ == "__main__":
    system = EmployeeManagementSystem()
    system.menu()
