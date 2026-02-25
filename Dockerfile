FROM python:3.13-slim

WORKDIR /app

# Install system build dependencies (cmake is needed for qiskit-aer)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first to leverage Docker cache
COPY requirements.txt .

# CRITICAL: Install qiskit-aer separately with --no-deps to avoid pulling symengine
RUN pip install --no-cache-dir --no-deps qiskit-aer==0.15.1

# Install the rest of the dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Command to run the application
CMD ["uvicorn", "mindtech.api.simple_app:app", "--host", "0.0.0.0", "--port", "10000"]