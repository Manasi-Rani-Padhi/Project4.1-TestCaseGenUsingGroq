#!/usr/bin/env python3
"""
Simple server starter script
"""

import subprocess
import time
import requests
import sys
import os

def start_server():
    """Start the Flask server in the background"""
    print("🚀 Starting Flask server...")
    
    # Start the server in background
    process = subprocess.Popen([
        sys.executable, 'app.py'
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    # Give it time to start
    print("⏳ Waiting for server to start...")
    time.sleep(3)
    
    # Test if server is responding
    try:
        response = requests.get('http://localhost:5000/health', timeout=5)
        if response.status_code == 200:
            print("✅ Server started successfully!")
            print(f"🌐 Open your browser to: http://localhost:5000")
            print(f"📊 API Status: {response.json()}")
            return process
        else:
            print(f"❌ Server responded with status: {response.status_code}")
            return None
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to server")
        return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

if __name__ == "__main__":
    process = start_server()
    if process:
        print("\n💡 Press Ctrl+C to stop the server")
        try:
            process.wait()
        except KeyboardInterrupt:
            print("\n🛑 Stopping server...")
            process.terminate()