from mcp.server.fastmcp import FastMCP
import db_local
import db_online

mcp = FastMCP("employee-db")

db_local.create_table()
db_local.seed_data()
 
@mcp.tool()
def get_employee(empid: str):
    emp = db_local.get_employee(empid)
    if emp:
        return dict(emp)

    emp = db_online.get_employee(empid)
    if emp:
        db_local.create_employee(
            emp['empid'], emp['empname'], emp['dob'], emp['role'],
            emp['region'], emp['email'], emp['salary'],
            emp['currentworkinglocation']
        )
        return emp

    return {"error": "Employee not found"}

@mcp.tool()
def get_all_employees():
    return {
        "local": [dict(e) for e in db_local.get_all_employees()],
        "online": db_online.get_all_employees()
    }

@mcp.tool()
def create_employee(employee: dict):
    """
    Create a new employee.
    Required keys:
    empid, empname, dob, role, region, email, salary, currentworkinglocation
    """
    required = [
        "empid", "empname", "dob", "role",
        "region", "email", "salary", "currentworkinglocation"
    ]

    missing = [k for k in required if k not in employee]
    if missing:
        return {"error": f"Missing fields: {missing}"}

    db_online.create_employee(**employee)
    db_local.create_employee(**employee)

    return {"status": "created", "empid": employee["empid"]}


@mcp.tool()
def update_employee(empid: str, updates: dict):
    """
    Update employee fields.
    """
    if not updates:
        return {"error": "No update fields provided"}

    db_online.update_employee(
        empid,
        updates.get("empname"),
        updates.get("dob"),
        updates.get("role"),
        updates.get("region"),
        updates.get("email"),
        updates.get("salary"),
        updates.get("currentworkinglocation")
    )

    db_local.update_employee(
        empid,
        updates.get("empname"),
        updates.get("dob"),
        updates.get("role"),
        updates.get("region"),
        updates.get("email"),
        updates.get("salary"),
        updates.get("currentworkinglocation")
    )

    return {"status": "updated", "empid": empid}


@mcp.tool()
def delete_employee(empid: str):
    if not empid:
        return {"error": "empid is required"}

    db_online.delete_employee(empid)
    db_local.delete_employee(empid)
    return {"status": "deleted", "empid": empid}


@mcp.tool()
def sync_db():
    """
    Synchronize uncommon employee records between local SQLite and Supabase.
    """
    synced_to_online = []
    synced_to_local = []

    # Fetch IDs
    local_employees = {
        dict(e)['empid']: dict(e)
        for e in db_local.get_all_employees()
    }

    online_employees = {
        e['empid']: e
        for e in db_online.get_all_employees()
    }

    # Local → Online
    for empid, emp in local_employees.items():
        if empid not in online_employees:
            db_online.create_employee(
                emp['empid'],
                emp['empname'],
                emp['dob'],
                emp['role'],
                emp['region'],
                emp['email'],
                emp['salary'],
                emp['currentworkinglocation']
            )
            synced_to_online.append(empid)

    # Online → Local
    for empid, emp in online_employees.items():
        if empid not in local_employees:
            db_local.create_employee(
                emp['empid'],
                emp['empname'],
                emp['dob'],
                emp['role'],
                emp['region'],
                emp['email'],
                emp['salary'],
                emp['currentworkinglocation']
            )
            synced_to_local.append(empid)

    return {
        "status": "sync_complete",
        "synced_to_online": synced_to_online,
        "synced_to_local": synced_to_local
    }


if __name__ == "__main__":
    mcp.run()


'''
from mcp.server.fastmcp import FastMCP
import db_local
import db_online

mcp = FastMCP("employee-db")

# ---------- INIT ----------
# def bootstrap():
db_local.create_table()
db_local.seed_data()



# ---------- TOOLS ----------
@mcp.tool()
def get_employee(empid: str):
    emp = db_local.get_employee(empid)
    if emp:
        return dict(emp)

    emp = db_online.get_employee(empid)
    if emp:
        db_local.create_employee(**emp)
        return emp

    return {"error": "Employee not found"}

@mcp.tool()
def get_all_employees():
    return {
        "local": [dict(e) for e in db_local.get_all_employees()],
        "online": db_online.get_all_employees()
    }

@mcp.tool()
def sync_db():
    local = {e["empid"]: e for e in map(dict, db_local.get_all_employees())}
    online = {e["empid"]: e for e in db_online.get_all_employees()}

    for empid, emp in local.items():
        if empid not in online:
            db_online.create_employee(**emp)

    for empid, emp in online.items():
        if empid not in local:
            db_local.create_employee(**emp)

    return {"status": "sync_complete"}

if __name__ == "__main__":
    mcp.run()

'''
