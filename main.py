from fastapi import FastAPI
import mysql.connector
from pydantic import BaseModel

# Create FastAPI app
app = FastAPI()

# ---------------- DATABASE CONNECTION ----------------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1229",   # Your MySQL password
    database="employee_db"
)

cursor = db.cursor()


# ---------------- PYDANTIC MODEL ----------------
class Employee(BaseModel):
    employee_id: int
    employee_name: str
    department: str
    salary: float
    phone_number: str


# ---------------- ADD EMPLOYEE ----------------
@app.post("/add_employee")
def add_employee(emp: Employee):

    query = """
    INSERT INTO employee
    (employee_id, employee_name, department, salary, phone_number)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (
        emp.employee_id,
        emp.employee_name,
        emp.department,
        emp.salary,
        emp.phone_number
    )

    cursor.execute(query, values)
    db.commit()

    return {"message": "Employee added successfully"}


# ---------------- VIEW EMPLOYEE ----------------
@app.get("/view_employee")
def view_employee():

    query = "SELECT * FROM employee"
    cursor.execute(query)

    data = cursor.fetchall()

    return {"employees": data}


# ---------------- UPDATE SALARY ----------------
@app.put("/update_salary/{employee_id}")
def update_salary(employee_id: int, salary: float):

    query = """
    UPDATE employee
    SET salary = %s
    WHERE employee_id = %s
    """

    cursor.execute(query, (salary, employee_id))
    db.commit()

    return {"message": "Salary updated successfully"}


# ---------------- CALCULATE BONUS ----------------
@app.get("/calculate_bonus/{employee_id}")
def calculate_bonus(employee_id: int):

    query = """
    SELECT salary
    FROM employee
    WHERE employee_id = %s
    """

    cursor.execute(query, (employee_id,))
    data = cursor.fetchone()

    if data:
        salary = data[0]
        bonus = salary * 10 / 100

        return {
            "employee_id": employee_id,
            "salary": salary,
            "bonus": bonus
        }

    return {"message": "Employee not found"}


# ---------------- DELETE EMPLOYEE ----------------
@app.delete("/delete_employee/{employee_id}")
def delete_employee(employee_id: int):

    query = """
    DELETE FROM employee
    WHERE employee_id = %s
    """

    cursor.execute(query, (employee_id,))
    db.commit()

    return {"message": "Employee deleted successfully"}