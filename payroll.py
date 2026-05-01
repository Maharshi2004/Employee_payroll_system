from db import con

class Payroll:

    def add_or_update_salary(self, emp_id, basic, hra, da, deductions):
        cur = con.cursor()

        # check employee exists
        cur.execute("SELECT * FROM employees WHERE emp_id=%s", (emp_id,))
        if not cur.fetchone():
            print("Employee does not exist")
            return

        net = basic + hra + da - deductions

        cur.execute("""
        INSERT INTO salary (emp_id, basic, hra, da, deductions, net_salary)
        VALUES (%s,%s,%s,%s,%s,%s)
        ON DUPLICATE KEY UPDATE
        basic=%s, hra=%s, da=%s, deductions=%s, net_salary=%s
        """, (emp_id, basic, hra, da, deductions, net,
              basic, hra, da, deductions, net))

        con.commit()
        print("Salary Added/Updated")

    def update_salary(self, emp_id, basic, hra, da, deductions):
        cur = con.cursor()

        cur.execute("SELECT * FROM salary WHERE emp_id=%s", (emp_id,))
        if not cur.fetchone():
            print("Salary record not found")
            return

        net = basic + hra + da - deductions

        cur.execute("""
        UPDATE salary
        SET basic=%s, hra=%s, da=%s, deductions=%s, net_salary=%s
        WHERE emp_id=%s
        """, (basic, hra, da, deductions, net, emp_id))

        con.commit()
        print("Salary Updated")

    def generate_payslip(self, emp_id):
        cur = con.cursor()

        cur.execute("""
        SELECT e.name, e.department, s.basic, s.hra, s.da, s.deductions, s.net_salary
        FROM employees e
        JOIN salary s ON e.emp_id = s.emp_id
        WHERE e.emp_id=%s
        """, (emp_id,))

        data = cur.fetchone()

        if data:
            print("\n--- PAYSLIP ---")
            print("Name:", data[0])
            print("Department:", data[1])
            print("Basic:", data[2])
            print("HRA:", data[3])
            print("DA:", data[4])
            print("Deductions:", data[5])
            print("Net Salary:", data[6])
        else:
            print("No salary record found")

    def bonus(self, emp_id, percent):
        cur = con.cursor()

        cur.execute("SELECT net_salary FROM salary WHERE emp_id=%s", (emp_id,))
        data = cur.fetchone()

        if data:
            bonus = data[0] * percent / 100
            print("Bonus Amount:", bonus)
        else:
            print("Salary not found")