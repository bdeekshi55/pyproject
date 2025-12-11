import datetime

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

    print("✔ Attendance Marked!\n")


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
