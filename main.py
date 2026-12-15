
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Create the application first
app = FastAPI()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define the expected request data
class Calculation(BaseModel):
    num1: float
    num2: float
    operation: str

# Create the calculation endpoint
@app.post("/calculate")
def calculate(data: Calculation):

    if data.operation == "add":
        result = data.num1 + data.num2

    elif data.operation == "subtract":
        result = data.num1 - data.num2

    elif data.operation == "multiply":
        result = data.num1 * data.num2

    elif data.operation == "divide":
        if data.num2 == 0:
            return {"error": "Cannot divide by zero"}

        result = data.num1 / data.num2

    else:
        return {"error": "Invalid operation"}

    return {"result": result}
