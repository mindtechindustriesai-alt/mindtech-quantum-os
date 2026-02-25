FROM python:3.13-slim

WORKDIR /app

# Install system dependencies needed for building
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first
COPY requirements.txt .

# CRITICAL: Install numpy and other base packages first
RUN pip install --no-cache-dir numpy==2.2.4

# Download a pre-built wheel for qiskit-aer (no compilation needed)
RUN pip install --no-cache-dir --only-binary :all: qiskit-aer==0.15.1 || \
    pip install --no-cache-dir qiskit-aer==0.15.1

# Install the rest of the requirements, but exclude any that might bring symengine
RUN pip install --no-cache-dir -r requirements.txt --no-deps

# Manually install the core packages that were in requirements.txt
RUN pip install --no-cache-dir \
    fastapi==0.115.12 \
    uvicorn==0.34.0 \
    qiskit==1.4.2 \
    numpy==2.2.4 \
    pandas==2.2.3 \
    python-jose[cryptography]==3.5.0 \
    aiohttp==3.11.14

# Copy the rest of the application
COPY . .

CMD ["uvicorn", "mindtech.api.simple_app:app", "--host", "0.0.0.0", "--port", "10000"]