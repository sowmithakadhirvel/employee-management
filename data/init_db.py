from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base, Employee
from app.database import DATABASE_URL

def init_db():
    engine = create_engine(DATABASE_URL)
    Base.metadata.create_all(engine)

    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()

    # Initial employee records
    employees = [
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
    db.close()

if __name__ == "__main__":
    init_db()