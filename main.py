"""
FastAPI Server for SageMaker Calculator

This server provides a REST API interface to the SageMaker Calculator endpoint,
allowing easy HTTP access to mathematical calculations.

Features:
- REST API with automatic documentation
- Input validation using Pydantic models
- Error handling with proper HTTP status codes
- Direct integration with SageMaker endpoints

Usage:
    python main.py
    
Then visit:
- http://localhost:8000/docs for interactive API documentation
- http://localhost:8000/ for health check
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import boto3
import json
from typing import Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# FastAPI app with metadata
app = FastAPI(
    title="Calculator API",
    description="REST API interface for SageMaker Calculator endpoint",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# SageMaker client
try:
    runtime = boto3.client('sagemaker-runtime')
    logger.info("SageMaker runtime client initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize SageMaker client: {e}")
    raise

# Configuration - Update this with your endpoint name
ENDPOINT_NAME = 'pytorch-inference-2025-09-02-16-11-53-984'

class CalculationRequest(BaseModel):
    """
    Request model for mathematical calculations.
    
    Attributes:
        operation: The mathematical operation to perform
        a: First operand (required)
        b: Second operand (optional, required for binary operations)
    """
    operation: str = Field(
        ...,
        description="Mathematical operation",
        example="add",
        regex="^(add|subtract|multiply|divide|power|sqrt|sin|cos|tan|log)$"
    )
    a: float = Field(
        ...,
        description="First operand",
        example=10.0
    )
    b: Optional[float] = Field(
        None,
        description="Second operand (required for binary operations)",
        example=5.0
    )
    
    class Config:
        schema_extra = {
            "examples": [
                {
                    "operation": "add",
                    "a": 10,
                    "b": 5
                },
                {
                    "operation": "sqrt",
                    "a": 16
                },
                {
                    "operation": "sin",
                    "a": 90
                }
            ]
        }

class CalculationResponse(BaseModel):
    """
    Response model for successful calculations.
    """
    operation: str
    input_a: float
    input_b: Optional[float]
    result: float
    status: str

@app.post(
    "/calculate",
    response_model=CalculationResponse,
    summary="Perform Mathematical Calculation",
    description="Execute a mathematical operation using the SageMaker Calculator endpoint"
)
async def calculate(request: CalculationRequest):
    """
    Perform a mathematical calculation using the SageMaker endpoint.
    
    Args:
        request: CalculationRequest containing operation and operands
        
    Returns:
        CalculationResponse with the result
        
    Raises:
        HTTPException: 400 for calculation errors, 500 for server errors
        
    Examples:
        - Addition: {"operation": "add", "a": 10, "b": 5}
        - Square root: {"operation": "sqrt", "a": 16}
        - Sine: {"operation": "sin", "a": 90}
    """
    
    logger.info(f"Received calculation request: {request.operation}({request.a}, {request.b})")
    
    try:
        # Prepare payload for SageMaker
        payload = {"operation": request.operation, "a": request.a}
        if request.b is not None:
            payload["b"] = request.b
        
        # Call SageMaker endpoint
        response = runtime.invoke_endpoint(
            EndpointName=ENDPOINT_NAME,
            ContentType='application/json',
            Body=json.dumps(payload)
        )
        
        # Parse response
        result = json.loads(response['Body'].read().decode())
        
        # Handle calculation errors
        if result.get('status') == 'error':
            logger.warning(f"Calculation error: {result.get('error')}")
            raise HTTPException(status_code=400, detail=result.get('error'))
        
        logger.info(f"Calculation successful: {result.get('result')}")
        return result
        
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Handle unexpected errors
        logger.error(f"Unexpected error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get(
    "/",
    summary="Health Check",
    description="Check if the API server is running"
)
async def root():
    """
    Health check endpoint.
    
    Returns:
        dict: Status message indicating the API is running
    """
    return {"message": "Calculator API is running", "endpoint": ENDPOINT_NAME}

@app.get(
    "/health",
    summary="Detailed Health Check",
    description="Detailed health information including SageMaker endpoint status"
)
async def health():
    """
    Detailed health check including SageMaker endpoint validation.
    
    Returns:
        dict: Detailed health status
    """
    try:
        # Test SageMaker endpoint with a simple calculation
        test_payload = {"operation": "add", "a": 1, "b": 1}
        response = runtime.invoke_endpoint(
            EndpointName=ENDPOINT_NAME,
            ContentType='application/json',
            Body=json.dumps(test_payload)
        )
        
        result = json.loads(response['Body'].read().decode())
        
        return {
            "status": "healthy",
            "api_server": "running",
            "sagemaker_endpoint": "accessible",
            "endpoint_name": ENDPOINT_NAME,
            "test_calculation": result.get('status') == 'success'
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "api_server": "running",
            "sagemaker_endpoint": "error",
            "endpoint_name": ENDPOINT_NAME,
            "error": str(e)
        }

if __name__ == "__main__":
    import uvicorn
    
    logger.info(f"Starting Calculator API server...")
    logger.info(f"SageMaker endpoint: {ENDPOINT_NAME}")
    logger.info(f"API documentation: http://localhost:8000/docs")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )