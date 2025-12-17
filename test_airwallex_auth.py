#!/usr/bin/env python3
"""
Test Airwallex Authentication
Tests different authentication methods based on official API docs
"""

import requests
import json
from datetime import datetime
from config import AIRWALLEX_CONFIG

def test_airwallex_auth():
    """Test Airwallex authentication with different methods"""
    
    print("="*60)
    print("AIRWALLEX AUTHENTICATION TEST")
    print("="*60)
    
    client_id = AIRWALLEX_CONFIG['client_id']
    api_key = AIRWALLEX_CONFIG['api_key']
    base_url = AIRWALLEX_CONFIG['base_url']
    auth_url = AIRWALLEX_CONFIG['auth_url']
    
    print(f"Client ID: {client_id[:20]}...")
    print(f"API Key: {api_key[:20]}...")
    print(f"Base URL: {base_url}")
    print(f"Auth URL: {auth_url}")
    print()
    
    # Test Method 1: Direct API Key authentication (Bearer token)
    print("🔄 METHOD 1: Testing API Key as Bearer token...")
    print("="*40)
    
    headers1 = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Authorization': f'Bearer {api_key}'
    }
    
    try:
        response1 = requests.get(
            f"{base_url}/accounts",
            headers=headers1,
            timeout=30
        )
        
        print(f"Status Code: {response1.status_code}")
        print(f"Response Headers: {dict(response1.headers)}")
        
        if response1.status_code == 200:
            print("✅ SUCCESS! API Key method works!")
            data = response1.json()
            print(f"Response: {json.dumps(data, indent=2)}")
            return True
        else:
            print(f"❌ Failed: {response1.status_code}")
            print(f"Response: {response1.text}")
            
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test Method 2: OAuth client credentials
    print("\n🔄 METHOD 2: Testing OAuth client credentials...")
    print("="*40)
    
    auth_payload = {
        "client_id": client_id,
        "client_secret": api_key,
        "grant_type": "client_credentials"
    }
    
    headers2 = {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
    }
    
    try:
        auth_response = requests.post(
            auth_url,
            headers=headers2,
            json=auth_payload,
            timeout=30
        )
        
        print(f"Auth Status Code: {auth_response.status_code}")
        print(f"Auth Response: {auth_response.text}")
        
        if auth_response.status_code == 200:
            token_data = auth_response.json()
            if 'token' in token_data:
                print("✅ SUCCESS! OAuth method works!")
                print(f"Token: {token_data['token'][:20]}...")
                
                # Test the token with an API call
                headers_with_token = {
                    'Content-Type': 'application/json',
                    'Accept': 'application/json',
                    'Authorization': f'Bearer {token_data["token"]}'
                }
                
                api_response = requests.get(
                    f"{base_url}/accounts",
                    headers=headers_with_token,
                    timeout=30
                )
                
                print(f"API Status Code: {api_response.status_code}")
                if api_response.status_code == 200:
                    print("✅ API call with token successful!")
                    data = api_response.json()
                    print(f"Response: {json.dumps(data, indent=2)}")
                    return True
                else:
                    print(f"❌ API call failed: {api_response.text}")
            else:
                print("❌ No token in response")
        else:
            print("❌ OAuth authentication failed")
            
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test Method 3: API Key in header (alternative format)
    print("\n🔄 METHOD 3: Testing API Key in custom header...")
    print("="*40)
    
    headers3 = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'x-api-key': api_key
    }
    
    try:
        response3 = requests.get(
            f"{base_url}/accounts",
            headers=headers3,
            timeout=30
        )
        
        print(f"Status Code: {response3.status_code}")
        print(f"Response: {response3.text}")
        
        if response3.status_code == 200:
            print("✅ SUCCESS! Custom header method works!")
            return True
            
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test Method 4: Client ID in header
    print("\n🔄 METHOD 4: Testing Client ID in header...")
    print("="*40)
    
    headers4 = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'x-client-id': client_id,
        'Authorization': f'Bearer {api_key}'
    }
    
    try:
        response4 = requests.get(
            f"{base_url}/accounts",
            headers=headers4,
            timeout=30
        )
        
        print(f"Status Code: {response4.status_code}")
        print(f"Response: {response4.text}")
        
        if response4.status_code == 200:
            print("✅ SUCCESS! Client ID header method works!")
            return True
            
    except Exception as e:
        print(f"❌ Error: {e}")
    
    return False

def main():
    """Main function"""
    success = test_airwallex_auth()
    
    if not success:
        print("\n" + "="*60)
        print("ALL AUTHENTICATION METHODS FAILED")
        print("="*60)
        print("🔧 TROUBLESHOOTING STEPS:")
        print("1. Verify your API credentials in config.py")
        print("2. Check if your Airwallex account is active")
        print("3. Ensure your IP is whitelisted (if required)")
        print("4. Contact Airwallex support for API access")
        print("5. Visit: https://www.airwallex.com/docs/api")
        print()
        print("📋 CREDENTIALS CHECKLIST:")
        print("   - Client ID should be from Airwallex dashboard")
        print("   - API Key should be from API Keys section")
        print("   - Account should have API access enabled")
        print("   - No IP restrictions or whitelist requirements")

if __name__ == "__main__":
    main() 