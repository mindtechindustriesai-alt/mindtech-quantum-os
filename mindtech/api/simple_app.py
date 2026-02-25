from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import platform
import sys
import random

app = FastAPI(
    title="MindTech Quantum OS",
    description="Africa's First Quantum Operating System",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "message": "⚛️ Welcome to MindTech Quantum OS",
        "status": "operational",
        "version": "0.1.0",
        "timestamp": datetime.now().isoformat(),
        "documentation": "/docs"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "python": sys.version.split()[0],
        "system": platform.system(),
        "time": datetime.now().isoformat()
    }

@app.get("/api/v1/quantum/bell")
async def run_bell_circuit():
    # Simulate Bell state measurement
    results = {
        "00": random.randint(480, 520),
        "11": random.randint(480, 520),
        "01": random.randint(0, 20),
        "10": random.randint(0, 20)
    }
    
    total = sum(results.values())
    correlation = (results["00"] + results["11"]) / total * 100
    
    return {
        "measurements": results,
        "total_shots": total,
        "correlation": round(correlation, 2),
        "job_id": f"sim_{datetime.now().timestamp()}",
        "backend": "qasm_simulator"
    }

if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*50)
    print("🚀 Starting MindTech Quantum OS API")
    print("="*50)
    print("📡 Local: http://localhost:8000")
    print("📚 Docs:  http://localhost:8000/docs")
    print("="*50 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)
