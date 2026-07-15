#!/usr/bin/env python3
"""
Run script for Uncensored Chat AI
Starts both backend and frontend servers
"""
import os
import sys
import subprocess
import time
from pathlib import Path

def main():
    project_root = Path(__file__).parent.parent
    backend_dir = project_root / "backend"
    frontend_dir = project_root / "frontend"

    print("=" * 60)
    print("🚀 Starting Uncensored Chat AI")
    print("=" * 60)

    # Start backend
    print("\n📡 Starting backend server...")
    backend_process = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app:app", "--reload", "--host", "0.0.0.0", "--port", "8000"],
        cwd=backend_dir,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    # Wait for backend to start
    time.sleep(2)

    # Start frontend
    print("🎨 Starting frontend server...")
    frontend_process = subprocess.Popen(
        ["npm", "run", "dev"],
        cwd=frontend_dir,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    print("\n" + "=" * 60)
    print("✅ Servers started!")
    print("=" * 60)
    print("\n🌐 Open your browser:")
    print("   Frontend: http://localhost:3000")
    print("   Backend API: http://localhost:8000")
    print("\n📚 API Docs: http://localhost:8000/docs")
    print("\nPress Ctrl+C to stop\n")

    try:
        backend_process.wait()
        frontend_process.wait()
    except KeyboardInterrupt:
        print("\n\n⛔ Shutting down...")
        backend_process.terminate()
        frontend_process.terminate()
        backend_process.wait()
        frontend_process.wait()
        print("✅ Shutdown complete")

if __name__ == "__main__":
    main()
