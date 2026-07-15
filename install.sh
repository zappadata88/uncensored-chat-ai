#!/bin/bash
# Quick install script for Unix/Linux/macOS

echo "=========================================="
echo "🚀 Uncensored Chat AI - Quick Install"
echo "=========================================="

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

# Check npm
if ! command -v npm &> /dev/null; then
    echo "❌ Node.js/npm is required but not installed."
    exit 1
fi

# Run install script
python3 scripts/install.py

if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "🎉 Ready to go!"
    echo "=========================================="
    echo ""
    echo "Run: python3 scripts/run.py"
    echo ""
fi
