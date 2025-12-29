import sqlite3
from pathlib import Path

# Always resolve DB relative to this file
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "local_db.sqlite"

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS employee (
            empid TEXT PRIMARY KEY,
            empname TEXT,
            dob TEXT,
            role TEXT,
            region TEXT,
            email TEXT,
            salary REAL,
            currentworkinglocation TEXT
        )
    ''')
    conn.commit()
    conn.close()

def seed_data():
    conn = get_db_connection()
    employees = [
        ('E001', 'John Doe', '1990-01-15', 'Manager', 'North', 'john.doe@example.com', 75000, 'New York'),
        ('E002', 'Jane Smith', '1985-05-20', 'Developer', 'South', 'jane.smith@example.com', 60000, 'Houston'),
        ('E003', 'Peter Jones', '1992-08-10', 'Analyst', 'West', 'peter.jones@example.com', 50000, 'Los Angeles'),
        ('E004', 'Mary Williams', '1988-11-25', 'HR', 'East', 'mary.williams@example.com', 55000, 'Boston'),
        ('E005', 'David Brown', '1995-03-30', 'Intern', 'North', 'david.brown@example.com', 30000, 'Chicago'),
        ('E006', 'Jack', '1990-01-01', 'Developer', 'South', 'jack@example.com', 10000, 'New York'),
        ('E007', 'Jill', '1990-01-02', 'Analyst', 'West', 'jill@example.com', 20000, 'Houston'),
        ('E008', 'Don Wills', '1990-01-03', 'HR', 'North', 'don.wills@example.com', 30000, 'Chicago'),
        ('E009', 'Rose', '1990-01-04', 'Manager', 'East', 'rose@example.com', 40000, 'Washington DC'),
        ('E010', 'Mayille', '1990-01-05', 'Intern', 'West', 'mayilee@example.com', 50000, 'New Jersey'),
    ]
    conn.executemany('INSERT OR IGNORE INTO employee VALUES (?, ?, ?, ?, ?, ?, ?, ?)', employees)
    conn.commit()
    conn.close()

def get_employee(empid):
    conn = get_db_connection()
    employee = conn.execute('SELECT * FROM employee WHERE empid = ?', (empid,)).fetchone()
    conn.close()
    return employee

def get_all_employees():
    conn = get_db_connection()
    employees = conn.execute('SELECT * FROM employee').fetchall()
    conn.close()
    return employees

def create_employee(empid, empname, dob, role, region, email, salary, currentworkinglocation):
    conn = get_db_connection()
    conn.execute('INSERT INTO employee VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
                 (empid, empname, dob, role, region, email, salary, currentworkinglocation))
    conn.commit()
    conn.close()

def update_employee(empid, empname, dob, role, region, email, salary, currentworkinglocation):
    conn = get_db_connection()
    conn.execute('''
        UPDATE employee
        SET empname = ?, dob = ?, role = ?, region = ?, email = ?, salary = ?, currentworkinglocation = ?
        WHERE empid = ?
    ''', (empname, dob, role, region, email, salary, currentworkinglocation, empid))
    conn.commit()
    conn.close()

def delete_employee(empid):
    conn = get_db_connection()
    conn.execute('DELETE FROM employee WHERE empid = ?', (empid,))
    conn.commit()
    conn.close()
