# Calculator FastAPI Server

A REST API server that provides HTTP access to the SageMaker Calculator endpoint.

## 🚀 Features

- **REST API Interface**: Easy HTTP access to SageMaker calculator
- **Automatic Documentation**: Interactive API docs with Swagger UI
- **Error Handling**: Proper HTTP status codes and error messages
- **Input Validation**: Pydantic models for request validation
- **AWS Integration**: Seamless connection to SageMaker endpoints

## 📋 Prerequisites

- Python 3.8+
- AWS credentials configured
- SageMaker Calculator endpoint deployed

## 🛠️ Installation

```bash
cd CalculatorAPI
pip install -r requirements.txt
```

## ⚙️ Configuration

Update the endpoint name in `main.py`:

```python
ENDPOINT_NAME = 'your-sagemaker-endpoint-name'
```

## 🏃‍♂️ Running the Server

```bash
python main.py
```

The server will start on `http://localhost:8000`

## 📖 API Documentation

### Interactive Docs
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Endpoints

#### Health Check
```http
GET /
```

**Response:**
```json
{
    "message": "Calculator API is running"
}
```

#### Calculate
```http
POST /calculate
```

**Request Body:**
```json
{
    "operation": "add",
    "a": 10,
    "b": 5
}
```

**Response:**
```json
{
    "operation": "add",
    "input_a": 10,
    "input_b": 5,
    "result": 15,
    "status": "success"
}
```

## 🧪 Testing with Postman

### 1. Basic Addition
- **Method**: POST
- **URL**: `http://localhost:8000/calculate`
- **Headers**: `Content-Type: application/json`
- **Body**:
```json
{
    "operation": "add",
    "a": 10,
    "b": 5
}
```

### 2. Square Root
- **Method**: POST
- **URL**: `http://localhost:8000/calculate`
- **Body**:
```json
{
    "operation": "sqrt",
    "a": 16
}
```

### 3. Trigonometric Function
- **Method**: POST
- **URL**: `http://localhost:8000/calculate`
- **Body**:
```json
{
    "operation": "sin",
    "a": 90
}
```

## 🔧 Supported Operations

| Operation | Parameters | Example |
|-----------|------------|---------|
| `add` | a, b | `{"operation": "add", "a": 10, "b": 5}` |
| `subtract` | a, b | `{"operation": "subtract", "a": 10, "b": 3}` |
| `multiply` | a, b | `{"operation": "multiply", "a": 4, "b": 7}` |
| `divide` | a, b | `{"operation": "divide", "a": 15, "b": 3}` |
| `power` | a, b | `{"operation": "power", "a": 2, "b": 3}` |
| `sqrt` | a | `{"operation": "sqrt", "a": 16}` |
| `sin` | a | `{"operation": "sin", "a": 90}` |
| `cos` | a | `{"operation": "cos", "a": 60}` |
| `tan` | a | `{"operation": "tan", "a": 45}` |
| `log` | a | `{"operation": "log", "a": 10}` |

## 🚨 Error Handling

### 400 Bad Request
```json
{
    "detail": "Missing required parameter: 'operation'"
}
```

### 500 Internal Server Error
```json
{
    "detail": "Division by zero"
}
```

## 🔒 Security Considerations

- The server uses AWS credentials from the environment
- Ensure proper IAM permissions for SageMaker access
- Consider adding authentication for production use
- Rate limiting may be needed for high-traffic scenarios

## 🐳 Docker Deployment (Optional)

```dockerfile
FROM python:3.8-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY main.py .
EXPOSE 8000

CMD ["python", "main.py"]
```

## 📊 Monitoring

### Health Check
```bash
curl http://localhost:8000/
```

### Server Logs
The server logs all requests and responses to the console.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Update documentation
5. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details.# CalculatorAPI
