from pydantic import BaseModel, RootModel
from typing import List, Optional

class Employee(BaseModel):
    employee_id: int
    age: int
    name: str

class EmployeeCreate(BaseModel):
    age: int
    name: str

class EmployeeList(RootModel[List[Employee]]):
    pass