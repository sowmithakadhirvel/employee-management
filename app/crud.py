from sqlalchemy.orm import Session
from .models import Employee
from .schemas import EmployeeCreate

def get_employee(db: Session, employee_id: int):
    return db.query(Employee).filter(Employee.employee_id == employee_id).first()

def get_all_employees(db: Session):
    """employees = [
        Employee(employee_id=1, age=25, name="Alice"),
        Employee(employee_id=2, age=30, name="Bob"),
        Employee(employee_id=3, age=28, name="Charlie"),
        Employee(employee_id=4, age=35, name="David"),
        Employee(employee_id=5, age=40, name="Eve"),
        Employee(employee_id=6, age=22, name="Frank"),
        Employee(employee_id=7, age=29, name="Grace"),
        Employee(employee_id=8, age=31, name="Heidi"),
        Employee(employee_id=9, age=27, name="Ivan"),
        Employee(employee_id=10, age=33, name="Judy"),
    ]

    db.add_all(employees)
    db.commit()
    db.close()"""
    return db.query(Employee).all()

def create_employee(db: Session, employee: EmployeeCreate):
    db_employee = Employee(**employee.dict())
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee