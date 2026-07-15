#!/usr/bin/env python3
"""
Installation script for Uncensored Chat AI
"""
import os
import sys
import subprocess
from pathlib import Path

def run_command(cmd, cwd=None):
    """Run a shell command"""
    print(f"\n▶ {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=cwd)
    if result.returncode != 0:
        print(f"❌ Command failed: {' '.join(cmd)}")
        sys.exit(1)
    print("✅ Success")

def main():
    project_root = Path(__file__).parent.parent
    backend_dir = project_root / "backend"
    frontend_dir = project_root / "frontend"

    print("=" * 60)
    print("🚀 Uncensored Chat AI - Installation")
    print("=" * 60)

    # Install Python dependencies
    print("\n📦 Installing Python dependencies...")
    run_command(
        [sys.executable, "-m", "pip", "install", "-r", str(backend_dir / "requirements.txt")],
        cwd=backend_dir
    )

    # Install Node dependencies
    print("\n📦 Installing Node.js dependencies...")
    if not (frontend_dir / "node_modules").exists():
        run_command(["npm", "install"], cwd=frontend_dir)

    print("\n" + "=" * 60)
    print("✅ Installation complete!")
    print("=" * 60)
    print("\n📝 Next steps:")
    print(f"   1. Edit config.yaml to set your LLM provider")
    print(f"   2. Run: python scripts/run.py")
    print(f"   3. Open: http://localhost:3000")
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
