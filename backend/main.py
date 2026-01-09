from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.database.engine import create_db_and_tables
import backend.routes.tasks
from backend.utils.exceptions import (
    task_not_found_handler,
    user_mismatch_handler,
    validation_error_handler,
    TaskNotFoundException,
    UserMismatchException,
    ValidationError
)

app = FastAPI(title="Todo Backend API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register exception handlers
app.exception_handler(TaskNotFoundException)(task_not_found_handler)
app.exception_handler(UserMismatchException)(user_mismatch_handler)
app.exception_handler(ValidationError)(validation_error_handler)

@app.on_event("startup")
async def startup():
    await create_db_and_tables()

# Include the task routes
app.include_router(backend.routes.tasks.router, prefix="/api")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)