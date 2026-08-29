#!/usr/bin/env python3
import os
import sys
import subprocess

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    server_path = os.path.join(script_dir, "dashboard_server.py")
    print(f"Starting Airflow Usage Dashboard on http://localhost:8500 ...")
    subprocess.run([sys.executable, server_path])

if __name__ == "__main__":
    main()
