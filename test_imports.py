\"\"\"
MindTech Quantum OS - System Test
Run this to verify everything is working
\"\"\"

import sys
import platform
from datetime import datetime

print("=" * 60)
print("MINDTECH QUANTUM OS - SYSTEM CHECK")
print("=" * 60)
print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Python: {sys.version.split()[0]}")
print(f"System: {platform.system()} {platform.release()}")
print(f"Virtual Env: {sys.prefix != sys.base_prefix}")
print("-" * 60)

# Test critical imports
tests = [
    ("fastapi", "FastAPI"),
    ("qiskit", "QuantumCircuit"),
    ("numpy", "np"),
    ("pandas", "pd"),
    ("streamlit", "st"),
    ("redis", "Redis"),
    ("celery", "Celery"),
    ("jose", "jwt"),  # Changed from jwt to jose
    ("aiohttp", "aiohttp"),
]

passed = 0
failed = 0

for module_name, import_as in tests:
    try:
        if module_name == "fastapi":
            from fastapi import FastAPI
            print(f"✅ {module_name:<15} - OK")
        elif module_name == "qiskit":
            from qiskit import QuantumCircuit
            print(f"✅ {module_name:<15} - OK")
        elif module_name == "numpy":
            import numpy as np
            print(f"✅ {module_name:<15} - OK (version {np.__version__})")
        elif module_name == "pandas":
            import pandas as pd
            print(f"✅ {module_name:<15} - OK (version {pd.__version__})")
        elif module_name == "streamlit":
            import streamlit as st
            print(f"✅ {module_name:<15} - OK")
        elif module_name == "redis":
            import redis
            print(f"✅ {module_name:<15} - OK")
        elif module_name == "celery":
            from celery import Celery
            print(f"✅ {module_name:<15} - OK")
        elif module_name == "jose":  # Changed from jwt
            from jose import jwt
            print(f"✅ {module_name:<15} - OK (python-jose)")
        elif module_name == "aiohttp":
            import aiohttp
            print(f"✅ {module_name:<15} - OK")
        passed += 1
    except ImportError as e:
        print(f"❌ {module_name:<15} - FAILED: {e}")
        failed += 1

print("-" * 60)
print(f"RESULTS: {passed} passed, {failed} failed")
print("=" * 60)

if passed == len(tests):
    print("\n🎉 ALL SYSTEMS GO! Ready to build MindTech Quantum OS")
    print("\nNext steps:")
    print("1. Start your API: python mindtech/api/simple_app.py")
    print("2. Open browser to: http://localhost:8000")
    print("3. Check docs at: http://localhost:8000/docs")
else:
    print(f"\n⚠️  {failed} components missing. Install them with:")
    print("pip install fastapi qiskit numpy pandas streamlit redis celery python-jose[cryptography] aiohttp")
