FROM python:3.13-slim

WORKDIR /app

# Install system build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first
COPY requirements.txt .

# CRITICAL: Install qiskit WITHOUT its optional dependencies
RUN pip install --no-cache-dir --no-deps qiskit==1.4.2

# Install qiskit's core dependencies manually (excluding symengine)
RUN pip install --no-cache-dir \
    sympy==1.14.0 \
    dill==0.4.1 \
    psutil==7.2.2 \
    stevedore==5.7.0 \
    rustworkx==0.17.1 \
    numpy==2.2.4

# Install the rest of requirements
RUN pip install --no-cache-dir \
    fastapi==0.115.12 \
    uvicorn==0.34.0 \
    pandas==2.2.3 \
    python-jose[cryptography]==3.5.0 \
    aiohttp==3.11.14

# Copy the application
COPY . .

CMD ["uvicorn", "mindtech.api.simple_app:app", "--host", "0.0.0.0", "--port", "10000"]