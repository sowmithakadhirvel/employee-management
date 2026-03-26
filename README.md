# FastAPI Employee API

This project is a FastAPI application that provides a simple API for managing employee details. It includes endpoints to retrieve all employee records and to fetch specific employee details based on an employee ID.

## Project Structure

```
fastapi-employee-api
├── app
│   ├── main.py          # Entry point of the FastAPI application
│   ├── models.py        # SQLAlchemy models for the database
│   ├── schemas.py       # Pydantic schemas for data validation
│   ├── database.py      # Database connection and session management
│   ├── crud.py          # Database operations
│   ├── routers
│   │   └── employees.py  # API routes for employee operations
│   └── __init__.py      # Marks the app directory as a Python package
├── data
│   └── init_db.py       # Initializes the database with initial data
├── requirements.txt      # Project dependencies
├── README.md             # Project documentation
├── .gitignore            # Files to ignore in version control
└── alembic.ini          # Configuration for database migrations
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd fastapi-employee-api
   ```

2. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

3. **Initialize the database:**
   Run the following command to create the database and insert initial employee records:
   ```
   python data/init_db.py
   ```

4. **Run the application:**
   Start the FastAPI application using:
   ```
   uvicorn app.main:app --reload
   ```

5. **Access the API:**
   The API will be available at `http://127.0.0.1:8000`. You can access the following endpoints:
   - `GET /employees` - Retrieve all employee details
   - `GET /employees/{employee_id}` - Retrieve employee details by employee ID

## API Usage

- To retrieve all employees, send a GET request to `/employees`.
- To retrieve a specific employee by ID, send a GET request to `/employees/{employee_id}`, replacing `{employee_id}` with the actual ID of the employee.

## License

This project is licensed under the MIT License.