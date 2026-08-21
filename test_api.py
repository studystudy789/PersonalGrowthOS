#!/usr/bin/env python3
"""
Test script for Personal Growth OS API
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health check endpoint"""
    response = requests.get(f"{BASE_URL}/health")
    print(f"Health Check Response: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    return response.status_code == 200

def test_growth_generate_with_mock_key():
    """Test growth generate endpoint with mock API key"""
    payload = {
        "goal": "成为一名优秀的AI Engineer",
        "content": "OpenAI released a new model with improved reasoning capabilities and multimodal understanding. The model demonstrates significant advancements in complex problem-solving and can process both text and images simultaneously."
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/v1/growth/generate",
            json=payload,
            timeout=10
        )
        print(f"\nGrowth Generate Response Status: {response.status_code}")
        if response.status_code == 200:
            print(f"Response JSON: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
            return True
        else:
            print(f"Error Response: {response.json()}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"\nRequest failed: {e}")
        return False
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        return False

def main():
    print("=" * 50)
    print("Testing Personal Growth OS API")
    print("=" * 50)
    
    print("\n1. Testing health endpoint...")
    health_ok = test_health()
    
    print("\n2. Testing growth generate endpoint...")
    growth_ok = test_growth_generate_with_mock_key()
    
    print("\n" + "=" * 50)
    print("Test Summary:")
    print(f"  Health Check: {'PASS' if health_ok else 'FAIL'}")
    print(f"  Growth Generate: {'PASS' if growth_ok else 'FAIL'}")
    
    if not health_ok:
        print("\n❌ Health check failed! Make sure the server is running.")
    
    if not growth_ok:
        print("\n⚠️  Growth generate test failed (expected with invalid API key).")
        print("   Provide a valid DEEPSEEK_API_KEY in .env file for complete test.")
    
    print("\nTo run with valid API key:")
    print("1. Set DEEPSEEK_API_KEY in .env file")
    print("2. Restart the server")
    print("3. Run: python test_api.py")

if __name__ == "__main__":
    main()