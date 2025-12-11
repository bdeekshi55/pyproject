import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="employee_mgmt"
    )
from database import get_connection
import datetime

# ------------------------------
# Add Employee
# ------------------------------
def add_employee():
    name = input("Enter employee name: ")
    role = input("Enter role: ")
    salary = int(input("Enter per-day salary: "))

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO employees (name, role, salary_per_day) VALUES (%s, %s, %s)",
        (name, role, salary)
    )
    conn.commit()
    conn.close()
    print("Employee added successfully!\n")


# ------------------------------
# View Employees
# ------------------------------
def view_employees():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM employees")
    rows = cur.fetchall()
    conn.close()

    print("\n--- Employee List ---")
    for r in rows:
        print(f"ID: {r[0]} | Name: {r[1]} | Role: {r[2]} | Salary/Day: {r[3]}")
    print()


# ------------------------------
# Mark Attendance
# ------------------------------
def mark_attendance():
    emp_id = int(input("Enter employee ID: "))
    status = input("Status (Present/Absent): ")
    date = datetime.date.today()

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO attendance (emp_id, date, status) VALUES (%s, %s, %s)",
        (emp_id, date, status)
    )
    conn.commit()
    conn.close()
    print("Attendance marked!\n")


# ------------------------------
# Show Attendance of an Employee
# ------------------------------
def show_attendance():
    emp_id = int(input("Enter employee ID: "))

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT date, status FROM attendance WHERE emp_id=%s", (emp_id,))
    rows = cur.fetchall()
    conn.close()

    print("\n--- Attendance Records ---")
    for r in rows:
        print(f"Date: {r[0]} | Status: {r[1]}")
    print()


# ------------------------------
# Payroll Calculation
# ------------------------------
def calculate_payroll():
    emp_id = int(input("Enter employee ID: "))
    month = input("Enter month (YYYY-MM): ")

    conn = get_connection()
    cur = conn.cursor()

    # Get salary
    cur.execute("SELECT salary_per_day FROM employees WHERE emp_id=%s", (emp_id,))
    salary = cur.fetchone()[0]

    # Count presents
    cur.execute("""
        SELECT COUNT(*) FROM attendance 
        WHERE emp_id=%s AND status='Present' AND DATE_FORMAT(date, '%Y-%m')=%s
    """, (emp_id, month))

    present_days = cur.fetchone()[0]
    total_salary = present_days * salary

    conn.close()

    print(f"\n--- Payroll for {month} ---")
    print(f"Present Days: {present_days}")
    print(f"Per Day Salary: ₹{salary}")
    print(f"Total Salary: ₹{total_salary}\n")


# ------------------------------
# Menu
# ------------------------------
def menu():
    while True:
        print("""
===============================
 Employee Management System
===============================
1. Add Employee
2. View Employees
3. Mark Attendance
4. Show Attendance
5. Calculate Payroll
6. Exit
""")
        choice = input("Enter choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            mark_attendance()
        elif choice == "4":
            show_attendance()
        elif choice == "5":
            calculate_payroll()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Try again.\n")


menu()
