#!/usr/bin/env python3
"""
Get Richpanel Users API Response
Focused script to retrieve users from https://api.richpanel.com/v1/users
"""

import requests
import json
from datetime import datetime
from config import RICHPANEL_CONFIG

def get_richpanel_users():
    """Get users from Richpanel API"""
    
    # Configuration
    api_key = RICHPANEL_CONFIG['api_key']
    base_url = "https://api.richpanel.com/v1"
    endpoint = "/users"
    
    # Headers with correct authentication
    headers = {
        'Accept': 'application/json',
        'Content-Type': 'application/json',
        'x-richpanel-key': api_key  # Correct auth method from docs
    }
    
    url = f"{base_url}{endpoint}"
    
    print("="*60)
    print("RICHPANEL USERS API REQUEST")
    print("="*60)
    print(f"URL: {url}")
    print(f"Method: GET")
    print(f"Headers: {json.dumps(headers, indent=2)}")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    try:
        # Make the request
        response = requests.get(url, headers=headers, timeout=30)
        
        print("="*60)
        print("RESPONSE DETAILS")
        print("="*60)
        print(f"Status Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        print(f"Response Length: {len(response.text)} characters")
        print()
        
        # Check if successful
        if response.status_code == 200:
            print("✅ SUCCESS! Users data retrieved:")
            print("="*60)
            
            try:
                # Parse JSON response
                users_data = response.json()
                
                # Pretty print the response
                print(json.dumps(users_data, indent=2))
                
                # Save to file
                filename = f"richpanel_users_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                with open(filename, 'w') as f:
                    json.dump(users_data, f, indent=2)
                
                print(f"\n💾 Response saved to: {filename}")
                
                # Summary if it's a list
                if isinstance(users_data, list):
                    print(f"\n📊 Found {len(users_data)} users")
                elif isinstance(users_data, dict) and 'data' in users_data:
                    print(f"\n📊 Found {len(users_data['data'])} users in data field")
                
            except json.JSONDecodeError as e:
                print("⚠️ Response is not valid JSON:")
                print(response.text)
                print(f"\nJSON Error: {e}")
                
        else:
            print("❌ REQUEST FAILED:")
            print("="*60)
            print(f"Status Code: {response.status_code}")
            print(f"Response: {response.text}")
            
            # Common error suggestions
            if response.status_code == 401:
                print("\n🔧 SUGGESTION: Check if API key is valid")
            elif response.status_code == 403:
                print("\n🔧 SUGGESTION: Check if API key has proper permissions")
            elif response.status_code == 404:
                print("\n🔧 SUGGESTION: Endpoint might not exist or be accessible")
                
    except requests.exceptions.Timeout:
        print("❌ REQUEST TIMEOUT: The request took too long to complete")
    except requests.exceptions.ConnectionError as e:
        print(f"❌ CONNECTION ERROR: {e}")
    except Exception as e:
        print(f"❌ UNEXPECTED ERROR: {e}")

def main():
    """Main function"""
    get_richpanel_users()

if __name__ == "__main__":
    main() 