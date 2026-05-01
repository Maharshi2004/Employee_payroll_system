from db import con

class Attendance:

    def mark_attendance(self, emp_id, present, leaves):
        cur = con.cursor()

        cur.execute("""
        INSERT INTO attendance (emp_id, present_days, leaves)
        VALUES (%s,%s,%s)
        ON DUPLICATE KEY UPDATE
        present_days=%s, leaves=%s
        """, (emp_id, present, leaves, present, leaves))

        con.commit()
        print("Attendance Updated")

    def view_attendance(self, emp_id):
        cur = con.cursor()

        cur.execute("SELECT * FROM attendance WHERE emp_id=%s", (emp_id,))
        data = cur.fetchone()

        if data:
            print("\nAttendance:", data)
        else:
            print("No attendance record")

    def delete_attendance(self, emp_id):
        cur = con.cursor()

        cur.execute("DELETE FROM attendance WHERE emp_id=%s", (emp_id,))
        con.commit()

        if cur.rowcount > 0:
            print("Attendance Deleted")
        else:
            print("No attendance record found")