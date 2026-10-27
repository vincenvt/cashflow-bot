#!/bin/bash
cd "$(dirname "$0")"
echo "============================================================"
echo "🚀 KHỞI ĐỘNG AUTONOMOUS CASHFLOW AGENT"
echo "============================================================"
echo "Mở Dashboard tại: http://localhost:8888"
open "http://localhost:8888"
python3 app.py
