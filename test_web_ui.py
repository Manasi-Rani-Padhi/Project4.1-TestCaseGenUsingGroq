#!/usr/bin/env python3
"""
Test script to validate the web UI functionality
"""

import requests
import json
import time

def test_web_ui():
    """Test the web UI API endpoints"""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing Web UI API")
    print("=" * 40)
    
    try:
        # Test health check
        print("1. Testing health check...")
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Health check passed: {data['status']}")
            print(f"   📊 API Available: {data['api_available']}")
        else:
            print(f"   ❌ Health check failed: {response.status_code}")
            return False
        
        # Test test case generation
        print("\n2. Testing test case generation...")
        test_data = {
            "query": "User registration with email verification",
            "context": "Web application with database storage"
        }
        
        response = requests.post(
            f"{base_url}/generate",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"   ✅ Test cases generated successfully!")
                print(f"   📝 Total test cases: {data['test_cases']['summary']['total_test_cases']}")
                print(f"   💾 Saved to: {data['filename']}")
                
                # Test download endpoint
                print("\n3. Testing download endpoint...")
                download_response = requests.get(f"{base_url}/download/{data['filename']}")
                if download_response.status_code == 200:
                    print("   ✅ Download endpoint working")
                else:
                    print(f"   ❌ Download failed: {download_response.status_code}")
                
            else:
                print(f"   ❌ Generation failed: {data.get('error')}")
                return False
        else:
            print(f"   ❌ API request failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
        
        print("\n🎉 All tests passed!")
        print(f"🌐 Web UI is running at: {base_url}")
        return True
        
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the server")
        print("   Make sure the Flask app is running: python app.py")
        return False
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        return False

if __name__ == "__main__":
    success = test_web_ui()
    if not success:
        print("\n💡 To start the web UI:")
        print("   python app.py")
        print("   Then open http://localhost:5000 in your browser")