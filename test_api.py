#!/usr/bin/env python3
"""
HoloCrypt API Test Script
Tests all API endpoints
"""

import requests
import json
import sys

# Base URL
BASE_URL = "http://localhost:5000/api/v1"

def print_response(name, response):
    """Pretty print API response"""
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text[:500]}")
    print()

def test_health_check():
    """Test health check endpoint"""
    response = requests.get(f"{BASE_URL}/health")
    print_response("Health Check", response)
    return response.status_code == 200

def test_encrypt_caesar():
    """Test Caesar cipher encryption"""
    data = {
        "message": "Hello World! This is a secret message.",
        "cipher_type": "caesar",
        "cipher_params": {"shift": 5}
    }
    response = requests.post(f"{BASE_URL}/encrypt", json=data)
    print_response("Encrypt - Caesar", response)
    
    if response.status_code == 200:
        return response.json().get('encrypted_text')
    return None

def test_decrypt(encrypted_text):
    """Test decryption"""
    data = {
        "encrypted_text": encrypted_text,
        "cipher_type": "caesar",
        "cipher_params": {"shift": 5}
    }
    response = requests.post(f"{BASE_URL}/decrypt", json=data)
    print_response("Decrypt", response)
    return response.status_code == 200

def test_validate_decrypt_correct():
    """Test validation with correct cipher"""
    data = {
        "encrypted_text": "Mjqqt Btwqi",
        "provided_cipher": "caesar",
        "provided_params": {"shift": 5},
        "actual_cipher": "caesar",
        "actual_params": {"shift": 5}
    }
    response = requests.post(f"{BASE_URL}/validate-decrypt", json=data)
    print_response("Validate Decrypt - Correct Cipher", response)
    return response.status_code == 200

def test_validate_decrypt_wrong():
    """Test validation with wrong cipher"""
    data = {
        "encrypted_text": "Mjqqt Btwqi",
        "provided_cipher": "caesar",
        "provided_params": {"shift": 3},
        "actual_cipher": "caesar",
        "actual_params": {"shift": 5}
    }
    response = requests.post(f"{BASE_URL}/validate-decrypt", json=data)
    print_response("Validate Decrypt - Wrong Cipher (Puzzle)", response)
    return response.status_code == 200

def test_list_ciphers():
    """Test list ciphers endpoint"""
    response = requests.get(f"{BASE_URL}/ciphers")
    print_response("List Ciphers", response)
    return response.status_code == 200

def test_cipher_clue():
    """Test cipher clue generation"""
    data = {
        "cipher_type": "caesar",
        "cipher_params": {"shift": 5}
    }
    response = requests.post(f"{BASE_URL}/cipher-clue", json=data)
    print_response("Generate Cipher Clue", response)
    return response.status_code == 200

def test_all_ciphers():
    """Test all cipher types"""
    test_cases = [
        {
            "name": "Vigenere",
            "cipher_type": "vigenere",
            "cipher_params": {"keyword": "SECRET"},
            "message": "Hello World"
        },
        {
            "name": "Atbash",
            "cipher_type": "atbash",
            "cipher_params": {},
            "message": "Hello World"
        },
        {
            "name": "Rail Fence",
            "cipher_type": "rail_fence",
            "cipher_params": {"rails": 3},
            "message": "Hello World"
        },
        {
            "name": "Substitution",
            "cipher_type": "substitution",
            "cipher_params": {"substitution_key": "QWERTYUIOPASDFGHJKLZXCVBNM"},
            "message": "Hello World"
        }
    ]
    
    for test in test_cases:
        data = {
            "message": test["message"],
            "cipher_type": test["cipher_type"],
            "cipher_params": test["cipher_params"]
        }
        response = requests.post(f"{BASE_URL}/encrypt", json=data)
        print_response(f"Encrypt - {test['name']}", response)

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("🔐 HoloCrypt API Test Suite")
    print("="*60)
    
    # Check if server is running
    try:
        requests.get(f"{BASE_URL}/health", timeout=2)
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Cannot connect to API server")
        print("Please start the server first: python3 app.py")
        sys.exit(1)
    
    tests_passed = 0
    tests_total = 0
    
    # Run tests
    tests = [
        ("Health Check", test_health_check),
        ("Encrypt Caesar", lambda: test_encrypt_caesar() is not None),
        ("List Ciphers", test_list_ciphers),
        ("Cipher Clue", test_cipher_clue),
        ("Validate Correct", test_validate_decrypt_correct),
        ("Validate Wrong", test_validate_decrypt_wrong),
    ]
    
    for name, test_func in tests:
        tests_total += 1
        try:
            if test_func():
                tests_passed += 1
                print(f"✅ {name} - PASSED")
            else:
                print(f"❌ {name} - FAILED")
        except Exception as e:
            print(f"❌ {name} - ERROR: {str(e)}")
    
    # Test all cipher types
    print("\n" + "="*60)
    print("Testing All Cipher Types")
    print("="*60)
    test_all_ciphers()
    
    # Encrypt and decrypt cycle
    print("\n" + "="*60)
    print("Testing Encrypt-Decrypt Cycle")
    print("="*60)
    encrypted = test_encrypt_caesar()
    if encrypted:
        tests_total += 1
        if test_decrypt(encrypted):
            tests_passed += 1
            print("✅ Encrypt-Decrypt Cycle - PASSED")
        else:
            print("❌ Encrypt-Decrypt Cycle - FAILED")
    
    # Summary
    print("\n" + "="*60)
    print("Test Summary")
    print("="*60)
    print(f"Tests Passed: {tests_passed}/{tests_total}")
    print(f"Success Rate: {(tests_passed/tests_total)*100:.1f}%")
    
    if tests_passed == tests_total:
        print("\n🎉 All tests passed!")
        return 0
    else:
        print(f"\n⚠️  {tests_total - tests_passed} test(s) failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())
