#!/usr/bin/env python3
"""
API Credentials Checker
Validates API credentials and provides troubleshooting tips
"""

import requests
import json
from datetime import datetime

def check_airwallex_credentials():
    """Check Airwallex credentials"""
    print("\n" + "="*50)
    print("AIRWALLEX CREDENTIALS CHECK")
    print("="*50)
    
    from config import AIRWALLEX_CONFIG
    
    print(f"Client ID: {AIRWALLEX_CONFIG['client_id'][:10]}...")
    print(f"API Key: {AIRWALLEX_CONFIG['api_key'][:10]}...")
    print(f"Base URL: {AIRWALLEX_CONFIG['base_url']}")
    
    # Test the credentials
    try:
        auth_payload = {
            "client_id": AIRWALLEX_CONFIG['client_id'],
            "client_secret": AIRWALLEX_CONFIG['api_key'],
            "grant_type": "client_credentials"
        }
        
        headers = {
            'Content-Type': 'application/json',
            'x-client-id': AIRWALLEX_CONFIG['client_id']
        }
        
        response = requests.post(
            AIRWALLEX_CONFIG['auth_url'],
            headers=headers,
            json=auth_payload,
            timeout=10
        )
        
        if response.status_code == 200:
            print("✅ Credentials are valid!")
            return True
        elif response.status_code == 403:
            print("❌ 403 Forbidden - Invalid credentials")
            print("   Possible issues:")
            print("   - Client ID or API key is incorrect")
            print("   - Account may be suspended")
            print("   - IP address not whitelisted")
        elif response.status_code == 401:
            print("❌ 401 Unauthorized - Authentication failed")
        else:
            print(f"❌ HTTP {response.status_code}: {response.text}")
            
    except Exception as e:
        print(f"❌ Connection error: {e}")
    
    return False

def check_paypal_credentials():
    """Check PayPal credentials"""
    print("\n" + "="*50)
    print("PAYPAL CREDENTIALS CHECK")
    print("="*50)
    
    from config import PAYPAL_CONFIG
    
    print(f"Client ID: {PAYPAL_CONFIG['client_id'][:10]}...")
    print(f"Client Secret: {PAYPAL_CONFIG['client_secret'][:10]}...")
    print(f"Sandbox URL: {PAYPAL_CONFIG['sandbox_url']}")
    
    # Test sandbox credentials first
    try:
        auth_payload = {
            'grant_type': 'client_credentials'
        }
        
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        
        # Use basic auth with client_id:client_secret
        import base64
        credentials = f"{PAYPAL_CONFIG['client_id']}:{PAYPAL_CONFIG['client_secret']}"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()
        headers['Authorization'] = f'Basic {encoded_credentials}'
        
        response = requests.post(
            f"{PAYPAL_CONFIG['sandbox_url']}/v1/oauth2/token",
            headers=headers,
            data=auth_payload,
            timeout=10
        )
        
        if response.status_code == 200:
            print("✅ Sandbox credentials are valid!")
            return True
        elif response.status_code == 401:
            print("❌ 401 Unauthorized - Invalid credentials")
            print("   Possible issues:")
            print("   - Client ID or Client Secret is incorrect")
            print("   - Using production credentials with sandbox URL")
            print("   - Account may be suspended")
        else:
            print(f"❌ HTTP {response.status_code}: {response.text}")
            
    except Exception as e:
        print(f"❌ Connection error: {e}")
    
    return False

def check_fairing_credentials():
    """Check Fairing credentials"""
    print("\n" + "="*50)
    print("FAIRING CREDENTIALS CHECK")
    print("="*50)
    
    from config import FAIRING_CONFIG
    
    print(f"API Key: {FAIRING_CONFIG['api_key'][:10]}...")
    print(f"API Secret: {FAIRING_CONFIG['api_secret'][:10]}...")
    print(f"Base URL: {FAIRING_CONFIG['base_url']}")
    
    # Test the credentials with a simple request
    try:
        import hmac
        import hashlib
        import time
        
        timestamp = str(int(time.time()))
        method = 'GET'
        path = '/surveys'
        body = ''
        
        message = f"{method}\n{path}\n{timestamp}\n{body}"
        signature = hmac.new(
            FAIRING_CONFIG['api_secret'].encode('utf-8'),
            message.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'X-Fairing-Api-Key': FAIRING_CONFIG['api_key'],
            'X-Fairing-Timestamp': timestamp,
            'X-Fairing-Signature': signature
        }
        
        response = requests.get(
            f"{FAIRING_CONFIG['base_url']}/surveys",
            headers=headers,
            timeout=10
        )
        
        if response.status_code == 200:
            print("✅ Credentials are valid!")
            return True
        elif response.status_code == 401:
            print("❌ 401 Unauthorized - Invalid credentials")
            print("   Possible issues:")
            print("   - API Key or API Secret is incorrect")
            print("   - Account may be suspended")
        elif response.status_code == 403:
            print("❌ 403 Forbidden - Access denied")
            print("   Possible issues:")
            print("   - IP address not whitelisted")
            print("   - Insufficient permissions")
        else:
            print(f"❌ HTTP {response.status_code}: {response.text}")
            
    except Exception as e:
        print(f"❌ Connection error: {e}")
    
    return False

def check_richpanel_credentials():
    """Check Richpanel credentials"""
    print("\n" + "="*50)
    print("RICHPANEL CREDENTIALS CHECK")
    print("="*50)
    
    from config import RICHPANEL_CONFIG
    
    print(f"API Key: {RICHPANEL_CONFIG['api_key'][:10]}...")
    print(f"Base URL: {RICHPANEL_CONFIG['base_url']}")
    
    # Test the credentials with a simple request
    try:
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': f'Bearer {RICHPANEL_CONFIG["api_key"]}'
        }
        
        response = requests.get(
            f"{RICHPANEL_CONFIG['base_url']}/conversations",
            headers=headers,
            timeout=10
        )
        
        if response.status_code == 200:
            print("✅ Credentials are valid!")
            return True
        elif response.status_code == 401:
            print("❌ 401 Unauthorized - Invalid API key")
            print("   Possible issues:")
            print("   - API key is incorrect or expired")
            print("   - Account may be suspended")
        elif response.status_code == 403:
            print("❌ 403 Forbidden - Access denied")
            print("   Possible issues:")
            print("   - IP address not whitelisted")
            print("   - Insufficient permissions")
        else:
            print(f"❌ HTTP {response.status_code}: {response.text}")
            
    except Exception as e:
        print(f"❌ Connection error: {e}")
    
    return False

def main():
    """Main function"""
    print("API CREDENTIALS VALIDATION")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    results = {
        'airwallex': check_airwallex_credentials(),
        'paypal': check_paypal_credentials(),
        'fairing': check_fairing_credentials(),
        'richpanel': check_richpanel_credentials()
    }
    
    # Summary
    print("\n" + "="*50)
    print("CREDENTIALS SUMMARY")
    print("="*50)
    
    valid = sum(1 for result in results.values() if result)
    invalid = len(results) - valid
    
    for api, result in results.items():
        status = "✅ VALID" if result else "❌ INVALID"
        print(f"{api.upper():<15} {status}")
    
    print(f"\nTotal: {valid} valid, {invalid} invalid")
    
    if invalid > 0:
        print("\n🔧 NEXT STEPS:")
        print("1. Check your API credentials in config.py")
        print("2. Verify your accounts are active")
        print("3. Check if IP whitelisting is required")
        print("4. Contact the respective API providers for support")
    else:
        print("\n🎉 All credentials are valid!")

if __name__ == "__main__":
    main() 