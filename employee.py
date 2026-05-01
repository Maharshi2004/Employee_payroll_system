from db import con

class Employee:
    # 🔐 REGISTER
    def register(self, name, dept, designation, username, password):
        cur = con.cursor()
        try:
            cur.execute("""
            INSERT INTO employees(name, department, designation, username, password)
            VALUES(%s,%s,%s,%s,%s)
            """, (name, dept, designation, username, password))

            con.commit()
            print("Registration Successful")

        except:
            print("Username already exists")


# 🔐 LOGIN
    def login(self, username, password):
        cur = con.cursor()

        cur.execute("""
        SELECT emp_id, name FROM employees
        WHERE username=%s AND password=%s
        """, (username, password))

        user = cur.fetchone()

        if user:
            print(f"Welcome {user[1]}")
            return user[0]
        else:
            print("Invalid Credentials")
            return None
    def add_employee(self, name, dept, designation):
        cur = con.cursor()
        cur.execute(
            "INSERT INTO employees (name, department, designation) VALUES (%s,%s,%s)",
            (name, dept, designation)
        )
        con.commit()
        print("Employee Added Successfully")

    def view_employees(self):
        cur = con.cursor()
        cur.execute("SELECT * FROM employees")

        print("\n--- EMPLOYEES ---")
        for row in cur.fetchall():
            print(row)

    def delete_employee(self, emp_id):
        cur = con.cursor()
        cur.execute("DELETE FROM employees WHERE emp_id=%s", (emp_id,))
        con.commit()

        if cur.rowcount > 0:
            print("Employee Deleted")
        else:
            print("Employee not found")