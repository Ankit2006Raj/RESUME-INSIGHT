#!/usr/bin/env python3
"""
Test script for the contact form API
"""
import requests
import json

def test_contact_form():
    """Test the contact form submission"""
    url = "http://127.0.0.1:5000/api/contact"
    
    test_data = {
        "fullName": "Ankit Raj",
        "email": "test@example.com",
        "subject": "Test Contact Form",
        "category": "general",
        "message": "This is a test message to verify the contact form is working properly."
    }
    
    try:
        response = requests.post(url, json=test_data, headers={'Content-Type': 'application/json'})
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 200:
            print("✅ Contact form is working correctly!")
        else:
            print("❌ Contact form test failed")
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the Flask app. Make sure it's running on http://127.0.0.1:5000")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_contact_form()