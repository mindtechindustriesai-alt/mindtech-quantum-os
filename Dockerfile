FROM python:3.13-slim

WORKDIR /app

# Install system build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first
COPY requirements.txt .

# Force all packages to use pre-built wheels (no compilation)
RUN pip install --no-cache-dir --only-binary :all: \
    numpy==2.2.4 \
    pandas==2.2.3 \
    aiohttp==3.11.14 \
    sympy==1.14.0 \
    fastapi==0.115.12 \
    uvicorn==0.34.0 \
    python-jose[cryptography]==3.5.0

# Install qiskit separately without deps
RUN pip install --no-cache-dir --no-deps qiskit==1.4.2

# Copy the rest of the application
COPY . .

CMD ["uvicorn", "mindtech.api.simple_app:app", "--host", "0.0.0.0", "--port", "10000"]