from employee import Employee
from payroll import Payroll
from attendance import Attendance

emp = Employee()
pay = Payroll()
att = Attendance()

while True:
    print("\n--- MAIN MENU ---")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = int(input("Enter choice: "))

    # 🔐 REGISTER
    if choice == 1:
        emp.register(
            input("Name: "),
            input("Department: "),
            input("Designation: "),
            input("Username: "),
            input("Password: ")
        )

    # 🔐 LOGIN
    elif choice == 2:
        username = input("Username: ")
        password = input("Password: ")

        emp_id = emp.login(username, password)

        if emp_id:
            while True:
                print("\n--- DASHBOARD ---")
                print("1. View Employees")
                print("2. Add/Update Salary")
                print("3. Update Salary")
                print("4. Delete Employee")
                print("5. Generate Payslip")
                print("6. Bonus")
                print("7. Attendance")
                print("8. Logout")

                ch = int(input("Enter choice: "))

                if ch == 1:
                    emp.view_employees()

                elif ch == 2:
                    pay.add_or_update_salary(
                        int(input("Emp ID: ")),
                        float(input("Basic: ")),
                        float(input("HRA: ")),
                        float(input("DA: ")),
                        float(input("Deductions: "))
                    )

                elif ch == 3:
                    pay.update_salary(
                        int(input("Emp ID: ")),
                        float(input("Basic: ")),
                        float(input("HRA: ")),
                        float(input("DA: ")),
                        float(input("Deductions: "))
                    )

                elif ch == 4:
                    emp.delete_employee(int(input("Emp ID: ")))

                elif ch == 5:
                    pay.generate_payslip(int(input("Emp ID: ")))

                elif ch == 6:
                    pay.bonus(
                        int(input("Emp ID: ")),
                        float(input("Bonus %: "))
                    )

                elif ch == 7:
                    print("\n1. Mark Attendance")
                    print("2. View Attendance")
                    print("3. Delete Attendance")

                    sub = int(input("Enter choice: "))

                    if sub == 1:
                        att.mark_attendance(
                            int(input("Emp ID: ")),
                            int(input("Present Days: ")),
                            int(input("Leaves: "))
                        )

                    elif sub == 2:
                        att.view_attendance(int(input("Emp ID: ")))

                    elif sub == 3:
                        att.delete_attendance(int(input("Emp ID: ")))

                elif ch == 8:
                    break
                print("Logged out")

    elif choice == 3:
        break
    print("Exit")