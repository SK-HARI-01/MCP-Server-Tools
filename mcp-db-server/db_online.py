# import os
# from supabase import create_client, Client
# from dotenv import load_dotenv

# load_dotenv()

# def get_db_connection() -> Client:
#     url: str = os.environ.get("SUPABASE_URL")
#     key: str = os.environ.get("SUPABASE_KEY")
#     supabase: Client = create_client(url, key)
#     return supabase

# def create_table():
#     # Supabase automatically creates tables based on your schema in the Supabase dashboard.
#     # We will assume the 'employee' table is already created.
#     pass

# def seed_data():
#     supabase = get_db_connection()
#     employees = [
#         {'empid': 'E001', 'empname': 'John Doe', 'dob': '1990-01-15', 'role': 'Manager', 'region': 'North', 'email': 'john.doe@example.com', 'salary': 75000, 'currentworkinglocation': 'New York'},
#         {'empid': 'E002', 'empname': 'Jane Smith', 'dob': '1985-05-20', 'role': 'Developer', 'region': 'South', 'email': 'jane.smith@example.com', 'salary': 60000, 'currentworkinglocation': 'Houston'},
#         {'empid': 'E003', 'empname': 'Peter Jones', 'dob': '1992-08-10', 'role': 'Analyst', 'region': 'West', 'email': 'peter.jones@example.com', 'salary': 50000, 'currentworkinglocation': 'Los Angeles'},
#         {'empid': 'E004', 'empname': 'Mary Williams', 'dob': '1988-11-25', 'role': 'HR', 'region': 'East', 'email': 'mary.williams@example.com', 'salary': 55000, 'currentworkinglocation': 'Boston'},
#         {'empid': 'E005', 'empname': 'David Brown', 'dob': '1995-03-30', 'role': 'Intern', 'region': 'North', 'email': 'david.brown@example.com', 'salary': 30000, 'currentworkinglocation': 'Chicago'},
#         {'empid': 'E011', 'empname': 'Peter', 'dob': '1980-01-01', 'role': 'Tester', 'region': 'North', 'email': 'peter@example.com', 'salary': 11000, 'currentworkinglocation': 'New York'},
#         {'empid': 'E012', 'empname': 'Mary Jane', 'dob': '1980-01-02', 'role': 'Analyst', 'region': 'East', 'email': 'marry.jane@example.com', 'salary': 22000, 'currentworkinglocation': 'New Jersey'},
#         {'empid': 'E013', 'empname': 'Harry', 'dob': '1996-01-03', 'role': 'HR', 'region': 'North', 'email': 'harry.hr@example.com', 'salary': 33000, 'currentworkinglocation': 'Queens'},
#         {'empid': 'E014', 'empname': 'Tony Stack', 'dob': '1999-01-04', 'role': 'Senior Developer', 'region': 'East', 'email': 'tony.stark@example.com', 'salary': 44000, 'currentworkinglocation': 'New York'},
#         {'empid': 'E015', 'empname': 'Pepper', 'dob': '2000-01-05', 'role': 'Assistant', 'region': 'East', 'email': 'pepper@example.com', 'salary': 55000, 'currentworkinglocation': 'New York'},
#     ]
    
#     for emp in employees:
#         supabase.table('employee').upsert(emp).execute()

# def get_employee(empid):
#     supabase = get_db_connection()
#     data, count = supabase.table('employee').select('*').eq('empid', empid).execute()
#     if count and data[1]:
#         return data[1][0]
#     return None


# def get_all_employees():
#     supabase = get_db_connection()
#     data, count = supabase.table('employee').select('*').execute()
#     return data[1] if count else []

# def create_employee(empid, empname, dob, role, region, email, salary, currentworkinglocation):
#     supabase = get_db_connection()
#     supabase.table('employee').insert({
#         'empid': empid,
#         'empname': empname,
#         'dob': dob,
#         'role': role,
#         'region': region,
#         'email': email,
#         'salary': salary,
#         'currentworkinglocation': currentworkinglocation,
#     }).execute()

# def update_employee(empid, empname, dob, role, region, email, salary, currentworkinglocation):
#     supabase = get_db_connection()
#     supabase.table('employee').update({
#         'empname': empname,
#         'dob': dob,
#         'role': role,
#         'region': region,
#         'email': email,
#         'salary': salary,
#         'currentworkinglocation': currentworkinglocation,
#     }).eq('empid', empid).execute()

# def delete_employee(empid):
#     supabase = get_db_connection()
#     supabase.table('employee').delete().eq('empid', empid).execute()




# db_online.py
import os
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

supabase = create_client(
    os.environ["SUPABASE_URL"],
    os.environ["SUPABASE_KEY"]
)

def get_employee(empid):
    res = supabase.table("employee").select("*").eq("empid", empid).execute()
    return res.data[0] if res.data else None

def get_all_employees():
    res = supabase.table("employee").select("*").execute()
    return res.data or []

def create_employee(**emp):
    supabase.table("employee").upsert(emp).execute()

def update_employee(**emp):
    supabase.table("employee").update(emp).eq("empid", emp["empid"]).execute()

def delete_employee(empid):
    supabase.table("employee").delete().eq("empid", empid).execute()

