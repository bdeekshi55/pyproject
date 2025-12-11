import mysql.connector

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

    print("✔ Employee Added Successfully!\n")


def view_employees():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM employees")
    rows = cur.fetchall()
    conn.close()

    print("\n--- Employee List ---")
    for r in rows:
        print(f"ID: {r[0]} | Name: {r[1]} | Role: {r[2]} | Salary/Day: ₹{r[3]}")
    print()
