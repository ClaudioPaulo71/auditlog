# Security Audit Engine - FastAPI & PostgreSQL

This project is a high-performance auditing system designed for **Global Information Security (GIS)** environments. 

## Tech Stack
- **FastAPI**: Asynchronous web framework.
- **PostgreSQL**: Robust relational database.
- **SQLAlchemy 2.0**: With `asyncpg` for non-blocking database operations.
- **Docker**: Containerized environment for easy deployment.
- **Pytest**: Automated testing suite.

## How to Run
1. Clone the repository.
2. Run `docker-compose up -d` to start the database.
3. Install dependencies: `pip install -r requirements.txt`.
4. Run `python init_db.py` to initialize schema.
5. Start the API: `uvicorn main:app --reload`.

## Testing
Run `pytest` to execute the automated test suite.