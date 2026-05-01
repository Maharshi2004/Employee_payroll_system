import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mahi@2004",
    database="payroll"
)

cur = con.cursor()

# 1. employees table (with login)
cur.execute("""
create table if not exists employees (
    emp_id int auto_increment primary key,
    name varchar(50),
    department varchar(50),
    designation varchar(50),
    username varchar(50) unique,
    password varchar(50)
)
""")

# 2. salary table
cur.execute("""
create table if not exists salary (
    emp_id int primary key,
    basic float,
    hra float,
    da float,
    deductions float,
    net_salary float,
    foreign key (emp_id) references employees(emp_id)
    on delete cascade
)
""")

# 3. attendance table
cur.execute("""
create table if not exists attendance (
    emp_id int primary key,
    present_days int,
    leaves int,
    foreign key (emp_id) references employees(emp_id)
    on delete cascade
)
""")

con.commit()


print("employees, salary, and attendance tables created successfully")