
import streamlit as st
import json
import os
import pandas as pd

st.set_page_config(
    page_title="Employee Management System",
    page_icon="👨‍💼",
    layout="wide"
)

# Employee class
class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = int(emp_id)
        self.name = name
        self.department = department
        self.salary = float(salary)
        self.next = None


# Employee Management System
class EmployeeManagementSystem:
    def __init__(self):
        self.head = None
        self.employee_hash = {}
        self.filename = "employees.json"

    def add_employee(self, emp_id, name, department, salary):
        if emp_id <= 0 or emp_id in self.employee_hash:
            return False, "Invalid or duplicate ID"

        if not name.strip() or not department.strip() or salary < 0:
            return False, "Invalid details"

        employee = Employee(emp_id, name, department, salary)

        if self.head is None:
            self.head = employee
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = employee

        self.employee_hash[emp_id] = employee
        return True, "Employee added successfully"

    def get_employees(self):
        employees = []
        current = self.head

        while current:
            employees.append({
                "ID": current.emp_id,
                "Name": current.name,
                "Department": current.department,
                "Salary": current.salary
            })
            current = current.next

        return employees

    def search_employee(self, emp_id):
        return self.employee_hash.get(emp_id)

    def update_employee(self, emp_id, name, department, salary):
        employee = self.search_employee(emp_id)

        if employee is None:
            return False, "Employee not found"

        if not name.strip() or not department.strip() or salary < 0:
            return False, "Invalid details"

        employee.name = name
        employee.department = department
        employee.salary = salary

        return True, "Employee updated successfully"

    def delete_employee(self, emp_id):
        if emp_id not in self.employee_hash:
            return False, "Employee not found"

        current = self.head
        previous = None

        while current:
            if current.emp_id == emp_id:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                del self.employee_hash[emp_id]
                return True, "Employee deleted successfully"

            previous = current
            current = current.next

        return False, "Employee not found"

    def sort_employees(self, key):
        employees = self.get_employees()

        if key == "ID":
            employees.sort(key=lambda x: x["ID"])
        elif key == "Name":
            employees.sort(key=lambda x: x["Name"].lower())
        elif key == "Salary":
            employees.sort(key=lambda x: x["Salary"])

        return employees

    def average_salary(self):
        if not self.employee_hash:
            return 0

        total = sum(
            e.salary for e in self.employee_hash.values()
        )
        return round(total / len(self.employee_hash), 2)

    def highest_salary(self):
        if not self.employee_hash:
            return None

        return max(
            self.employee_hash.values(),
            key=lambda e: e.salary
        )

    def save_to_file(self):
        with open(self.filename, "w") as file:
            json.dump(self.get_employees(), file, indent=4)

    def load_from_file(self):
        if not os.path.exists(self.filename):
            return

        with open(self.filename, "r") as file:
            employees = json.load(file)

        for data in employees:
            self.add_employee(
                int(data["ID"]),
                data["Name"],
                data["Department"],
                float(data["Salary"])
            )


# Initialize session
if "system" not in st.session_state:
    st.session_state.system = EmployeeManagementSystem()
    try:
        st.session_state.system.load_from_file()
    except (OSError, ValueError, KeyError, TypeError):
        st.warning("Could not load saved records.")

system = st.session_state.system

# Header
st.title("👨‍💼 Employee Management System")
st.write("Manage employee records using Linked Lists and Hash Tables.")

st.divider()

# Dashboard
employees = system.get_employees()

c1, c2, c3 = st.columns(3)

c1.metric("Total Employees", len(employees))
c2.metric("Average Salary", f"₹{system.average_salary():,.2f}")

highest = system.highest_salary()
c3.metric(
    "Highest Salary",
    f"₹{highest.salary:,.2f}" if highest else "₹0"
)

st.divider()

# Navigation
menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Add Employee",
        "Display Employees",
        "Search Employee",
        "Update Employee",
        "Delete Employee",
        "Sort Employees",
        "Salary Analysis",
        "Save Records"
    ]
)

# Dashboard
if menu == "Dashboard":
    st.subheader("Welcome to Employee Management System")
    st.write("Use the sidebar to manage employee records.")

    if employees:
        st.dataframe(
            pd.DataFrame(employees),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No employee records available.")

# Add employee
elif menu == "Add Employee":
    st.subheader("➕ Add New Employee")

    with st.form("add_form"):
        emp_id = st.number_input("Employee ID", min_value=1, step=1)
        name = st.text_input("Employee Name")
        department = st.text_input("Department")
        salary = st.number_input("Salary", min_value=0.0, step=100.0)

        submitted = st.form_submit_button("Add Employee")

        if submitted:
            success, message = system.add_employee(
                emp_id, name, department, salary
            )

            if success:
                st.success(message)
            else:
                st.error(message)

# Display employees
elif menu == "Display Employees":
    st.subheader("📋 Employee Records")

    if employees:
        st.dataframe(
            pd.DataFrame(employees),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No employees found.")

# Search employee
elif menu == "Search Employee":
    st.subheader("🔍 Search Employee")

    emp_id = st.number_input("Enter Employee ID", min_value=1, step=1)

    if st.button("Search"):
        employee = system.search_employee(emp_id)

        if employee:
            st.success("Employee found!")

            st.write("**ID:**", employee.emp_id)
            st.write("**Name:**", employee.name)
            st.write("**Department:**", employee.department)
            st.write("**Salary:**", f"₹{employee.salary:,.2f}")
        else:
            st.error("Employee not found.")

# Update employee
elif menu == "Update Employee":
    st.subheader("✏️ Update Employee")

    emp_id = st.number_input("Employee ID", min_value=1, step=1)

    employee = system.search_employee(emp_id)

    if employee:
        with st.form("update_form"):
            name = st.text_input("New Name", value=employee.name)
            department = st.text_input(
                "New Department", value=employee.department
            )
            salary = st.number_input(
                "New Salary", min_value=0.0,
                value=float(employee.salary), step=100.0
            )

            if st.form_submit_button("Update Employee"):
                success, message = system.update_employee(
                    emp_id, name, department, salary
                )

                if success:
                    st.success(message)
                else:
                    st.error(message)
    else:
        st.info("Enter an existing Employee ID to update.")

# Delete employee
elif menu == "Delete Employee":
    st.subheader("🗑️ Delete Employee")

    emp_id = st.number_input("Employee ID", min_value=1, step=1)

    employee = system.search_employee(emp_id)

    if employee:
        st.write("Employee:", employee.name)

        if st.button("Delete Employee"):
            success, message = system.delete_employee(emp_id)

            if success:
                st.success(message)
            else:
                st.error(message)
    else:
        st.info("Employee not found.")

# Sort employees
elif menu == "Sort Employees":
    st.subheader("↕️ Sort Employee Records")

    sort_by = st.selectbox(
        "Sort By",
        ["ID", "Name", "Salary"]
    )

    if st.button("Sort"):
        sorted_employees = system.sort_employees(sort_by)

        st.dataframe(
            pd.DataFrame(sorted_employees),
            use_container_width=True,
            hide_index=True
        )

# Salary analysis
elif menu == "Salary Analysis":
    st.subheader("📊 Salary Analysis")

    if employees:
        st.metric(
            "Average Salary",
            f"₹{system.average_salary():,.2f}"
        )

        highest = system.highest_salary()

        st.write("### Highest Paid Employee")
        st.write("**Name:**", highest.name)
        st.write("**Department:**", highest.department)
        st.write("**Salary:**", f"₹{highest.salary:,.2f}")

        chart_data = pd.DataFrame(employees)
        st.bar_chart(
            chart_data,
            x="Name",
            y="Salary"
        )
    else:
        st.info("Add employees to view salary analysis.")

# Save records
elif menu == "Save Records":
    st.subheader("💾 Save Employee Records")

    st.write("Save your employee records in JSON format.")

    if st.button("Save Records"):
        try:
            system.save_to_file()
            st.success("Records saved successfully!")
        except OSError:
            st.error("Error saving records.")

    if employees:
        json_data = json.dumps(employees, indent=4)

        st.download_button(
            "Download JSON Records",
            data=json_data,
            file_name="employees.json",
            mime="application/json"
        )

st.divider()
st.caption("Employee Management System | Python + Streamlit + DSA")
