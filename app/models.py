from sqlalchemy import Column, Integer, String
from .database import Base

class Employee(Base):
    __tablename__ = 'employee_details'

    employee_id = Column(Integer, primary_key=True, index=True)
    age = Column(Integer)
    name = Column(String)