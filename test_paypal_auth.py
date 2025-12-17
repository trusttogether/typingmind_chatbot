#!/usr/bin/env python3
"""
Test PayPal Authentication
Simple script to test PayPal API credentials
"""

import requests
import base64
import json
from datetime import datetime
from config import PAYPAL_CONFIG

def test_paypal_auth():
    """Test PayPal authentication with current credentials"""
    
    print("="*60)
    print("PAYPAL AUTHENTICATION TEST")
    print("="*60)
    
    # Current credentials
    client_id = PAYPAL_CONFIG['client_id']
    client_secret = PAYPAL_CONFIG['client_secret']
    base_url = PAYPAL_CONFIG['base_url']
    
    print(f"Client ID: {client_id[:20]}...")
    print(f"Client Secret: {client_secret[:20]}...")
    print(f"Base URL: {base_url}")
    print()
    
    # Check if credentials are identical
    if client_id == client_secret:
        print("❌ ISSUE DETECTED:")
        print("   Your client_id and client_secret are identical!")
        print("   This is incorrect - they should be different values.")
        print()
        print("🔧 TO FIX THIS:")
        print("   1. Go to https://developer.paypal.com/")
        print("   2. Log in to your PayPal Developer account")
        print("   3. Navigate to 'My Apps & Credentials'")
        print("   4. Find your app and copy the correct credentials")
        print("   5. Update config.py with the correct values")
        print()
        return False
    
    # Try authentication
    try:
        # Create Basic Auth header
        credentials = f"{client_id}:{client_secret}"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()
        
        auth_headers = {
            'Authorization': f'Basic {encoded_credentials}',
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        
        auth_data = {
            'grant_type': 'client_credentials'
        }
        
        print("🔄 Attempting authentication...")
        print(f"URL: {base_url}/v1/oauth2/token")
        print(f"Method: POST")
        print()
        
        # Make the request
        response = requests.post(
            f"{base_url}/v1/oauth2/token",
            headers=auth_headers,
            data=auth_data,
            timeout=30
        )
        
        print("="*60)
        print("RESPONSE DETAILS")
        print("="*60)
        print(f"Status Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        print()
        
        if response.status_code == 200:
            print("✅ SUCCESS! Authentication successful!")
            print("="*60)
            
            try:
                token_data = response.json()
                print("Access Token Details:")
                print(f"  Token Type: {token_data.get('token_type', 'N/A')}")
                print(f"  Expires In: {token_data.get('expires_in', 'N/A')} seconds")
                print(f"  App ID: {token_data.get('app_id', 'N/A')}")
                print(f"  Nonce: {token_data.get('nonce', 'N/A')}")
                
                # Save token info
                filename = f"paypal_token_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                with open(filename, 'w') as f:
                    json.dump(token_data, f, indent=2)
                print(f"\n💾 Token data saved to: {filename}")
                
                return True
                
            except json.JSONDecodeError:
                print("⚠️ Response is not valid JSON:")
                print(response.text)
                return False
                
        else:
            print("❌ AUTHENTICATION FAILED:")
            print("="*60)
            print(f"Status Code: {response.status_code}")
            print(f"Response: {response.text}")
            
            # Common error suggestions
            if response.status_code == 401:
                print("\n🔧 SUGGESTIONS:")
                print("   - Check if client_id and client_secret are correct")
                print("   - Verify you're using the right environment (sandbox vs production)")
                print("   - Make sure your PayPal app is active")
            elif response.status_code == 403:
                print("\n🔧 SUGGESTION: Check if your app has the required permissions")
            elif response.status_code == 404:
                print("\n🔧 SUGGESTION: Check if the API endpoint is correct")
            
            return False
            
    except requests.exceptions.Timeout:
        print("❌ REQUEST TIMEOUT: The request took too long to complete")
        return False
    except requests.exceptions.ConnectionError as e:
        print(f"❌ CONNECTION ERROR: {e}")
        return False
    except Exception as e:
        print(f"❌ UNEXPECTED ERROR: {e}")
        return False

def main():
    """Main function"""
    success = test_paypal_auth()
    
    if not success:
        print("\n" + "="*60)
        print("NEXT STEPS")
        print("="*60)
        print("1. Get correct PayPal API credentials from developer dashboard")
        print("2. Update config.py with the correct client_id and client_secret")
        print("3. Run this script again to test")
        print("4. Once authentication works, you can run paypal_client.py")

if __name__ == "__main__":
    main() 