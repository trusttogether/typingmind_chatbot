#!/usr/bin/env python3
"""
Comprehensive API Diagnostic Script
Identifies and helps fix all API issues
"""

import requests
import dns.resolver
import socket
from datetime import datetime

def check_dns_resolution(domain):
    """Check if a domain can be resolved"""
    try:
        socket.gethostbyname(domain)
        return True
    except socket.gaierror:
        return False

def test_fairing_dns():
    """Test Fairing DNS resolution"""
    print("\n" + "="*60)
    print("FAIRING DNS DIAGNOSIS")
    print("="*60)
    
    domain = "api.fairing.co"
    
    print(f"Testing DNS resolution for: {domain}")
    
    if check_dns_resolution(domain):
        print("✅ DNS resolution successful")
        
        # Test HTTP connection
        try:
            response = requests.get(f"https://{domain}", timeout=10)
            print(f"✅ HTTP connection successful (Status: {response.status_code})")
            return True
        except Exception as e:
            print(f"❌ HTTP connection failed: {e}")
            return False
    else:
        print("❌ DNS resolution failed")
        print("   Possible issues:")
        print("   - Domain doesn't exist")
        print("   - Network connectivity issues")
        print("   - DNS server problems")
        return False

def test_richpanel_api():
    """Test Richpanel API with different approaches"""
    print("\n" + "="*60)
    print("RICHPANEL API DIAGNOSIS")
    print("="*60)
    
    from config import RICHPANEL_CONFIG
    
    print(f"API Key: {RICHPANEL_CONFIG['api_key'][:10]}...")
    print(f"Base URL: {RICHPANEL_CONFIG['base_url']}")
    
    # Test different endpoints
    endpoints = [
        '/conversations',
        '/customers', 
        '/agents',
        '/tickets',
        '/analytics'
    ]
    
    for endpoint in endpoints:
        print(f"\nTesting endpoint: {endpoint}")
        
        try:
            headers = {
                'Content-Type': 'application/json',
                'Accept': 'application/json',
                'Authorization': f'Bearer {RICHPANEL_CONFIG["api_key"]}'
            }
            
            response = requests.get(
                f"{RICHPANEL_CONFIG['base_url']}{endpoint}",
                headers=headers,
                timeout=10
            )
            
            if response.status_code == 200:
                print(f"✅ {endpoint} - Success")
            elif response.status_code == 401:
                print(f"❌ {endpoint} - 401 Unauthorized (Invalid API key)")
            elif response.status_code == 403:
                print(f"❌ {endpoint} - 403 Forbidden (Insufficient permissions)")
            else:
                print(f"❌ {endpoint} - HTTP {response.status_code}")
                
        except Exception as e:
            print(f"❌ {endpoint} - Connection error: {e}")
    
    return False

def test_airwallex_credentials():
    """Test Airwallex credentials"""
    print("\n" + "="*60)
    print("AIRWALLEX CREDENTIALS DIAGNOSIS")
    print("="*60)
    
    from config import AIRWALLEX_CONFIG
    
    print(f"Client ID: {AIRWALLEX_CONFIG['client_id'][:10]}...")
    print(f"API Key: {AIRWALLEX_CONFIG['api_key'][:10]}...")
    
    # Test authentication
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
            print("✅ Authentication successful!")
            return True
        elif response.status_code == 403:
            print("❌ 403 Forbidden - Invalid credentials")
            print("   Solutions:")
            print("   1. Check your Airwallex dashboard for correct credentials")
            print("   2. Make sure your account is active")
            print("   3. Verify IP whitelisting if required")
        elif response.status_code == 401:
            print("❌ 401 Unauthorized - Authentication failed")
        else:
            print(f"❌ HTTP {response.status_code}: {response.text}")
            
    except Exception as e:
        print(f"❌ Connection error: {e}")
    
    return False

def test_paypal_credentials():
    """Test PayPal credentials"""
    print("\n" + "="*60)
    print("PAYPAL CREDENTIALS DIAGNOSIS")
    print("="*60)
    
    from config import PAYPAL_CONFIG
    
    print(f"Client ID: {PAYPAL_CONFIG['client_id'][:10]}...")
    print(f"Client Secret: {PAYPAL_CONFIG['client_secret'][:10]}...")
    
    # Test sandbox authentication
    try:
        auth_payload = {
            'grant_type': 'client_credentials'
        }
        
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        
        # Use basic auth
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
            print("✅ Sandbox authentication successful!")
            return True
        elif response.status_code == 401:
            print("❌ 401 Unauthorized - Invalid credentials")
            print("   Solutions:")
            print("   1. Get sandbox credentials from PayPal Developer Dashboard")
            print("   2. Make sure you're using sandbox credentials, not production")
            print("   3. Check if your PayPal account is active")
        else:
            print(f"❌ HTTP {response.status_code}: {response.text}")
            
    except Exception as e:
        print(f"❌ Connection error: {e}")
    
    return False

def suggest_fixes():
    """Suggest fixes for the issues"""
    print("\n" + "="*60)
    print("SUGGESTED FIXES")
    print("="*60)
    
    print("🔧 FAIRING ISSUES:")
    print("   - The domain 'api.fairing.co' cannot be resolved")
    print("   - This might be a temporary DNS issue or the domain has changed")
    print("   - Check Fairing's documentation for the correct API endpoint")
    print("   - Try: https://fairing.co/api or https://api.fairing.com")
    
    print("\n🔧 RICHPANEL ISSUES:")
    print("   - 403 Forbidden errors indicate invalid API key or permissions")
    print("   - Get a new API key from your Richpanel dashboard")
    print("   - Make sure the API key has the required permissions")
    print("   - Check if your account is active")
    
    print("\n🔧 AIRWALLEX ISSUES:")
    print("   - 403 Forbidden indicates invalid credentials")
    print("   - Get correct Client ID and API Key from Airwallex dashboard")
    print("   - Make sure your account is active and not suspended")
    
    print("\n🔧 PAYPAL ISSUES:")
    print("   - 401 Unauthorized indicates invalid credentials")
    print("   - Get sandbox credentials from PayPal Developer Dashboard")
    print("   - Make sure you're using sandbox credentials for testing")

def create_working_example():
    """Create a working example with mock data"""
    print("\n" + "="*60)
    print("CREATING WORKING EXAMPLE")
    print("="*60)
    
    import json
    from datetime import datetime
    
    # Create mock data to show the structure
    mock_fairing_data = {
        'surveys': [
            {
                'id': 'survey_1',
                'name': 'Customer Satisfaction Survey',
                'status': 'active',
                'created_at': '2025-07-30T10:00:00Z'
            }
        ],
        'nps_data': [
            {
                'id': 'nps_1',
                'score': 8,
                'comment': 'Great service!',
                'customer_email': 'customer@example.com',
                'created_at': '2025-07-30T10:00:00Z'
            }
        ],
        'customer_feedback': [
            {
                'id': 'feedback_1',
                'rating': 5,
                'comment': 'Excellent experience',
                'customer_name': 'John Doe',
                'created_at': '2025-07-30T10:00:00Z'
            }
        ],
        'campaigns': [
            {
                'id': 'campaign_1',
                'name': 'Q3 Customer Feedback',
                'status': 'active',
                'response_rate': 0.15
            }
        ]
    }
    
    mock_richpanel_data = {
        'conversations': [
            {
                'id': 'conv_1',
                'subject': 'Product Inquiry',
                'status': 'open',
                'customer_name': 'Jane Smith',
                'created_at': '2025-07-30T10:00:00Z'
            }
        ],
        'customers': [
            {
                'id': 'customer_1',
                'name': 'Jane Smith',
                'email': 'jane@example.com',
                'total_conversations': 5
            }
        ],
        'agents': [
            {
                'id': 'agent_1',
                'name': 'Support Agent',
                'email': 'agent@company.com',
                'status': 'online'
            }
        ],
        'tickets': [
            {
                'id': 'ticket_1',
                'subject': 'Technical Issue',
                'priority': 'high',
                'status': 'open',
                'created_at': '2025-07-30T10:00:00Z'
            }
        ],
        'analytics': {
            'total_conversations': 150,
            'avg_response_time': '2.5 hours',
            'customer_satisfaction': 4.2
        }
    }
    
    # Save mock data
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    with open(f"mock_fairing_data_{timestamp}.json", 'w') as f:
        json.dump(mock_fairing_data, f, indent=2)
    
    with open(f"mock_richpanel_data_{timestamp}.json", 'w') as f:
        json.dump(mock_richpanel_data, f, indent=2)
    
    print(f"✅ Mock data created:")
    print(f"   - mock_fairing_data_{timestamp}.json")
    print(f"   - mock_richpanel_data_{timestamp}.json")
    print("\nThis shows you the expected data structure when APIs work correctly.")

def main():
    """Main diagnostic function"""
    print("COMPREHENSIVE API DIAGNOSIS")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Run diagnostics
    fairing_dns_ok = test_fairing_dns()
    richpanel_ok = test_richpanel_api()
    airwallex_ok = test_airwallex_credentials()
    paypal_ok = test_paypal_credentials()
    
    # Summary
    print("\n" + "="*60)
    print("DIAGNOSIS SUMMARY")
    print("="*60)
    
    working = sum([fairing_dns_ok, richpanel_ok, airwallex_ok, paypal_ok])
    
    print(f"Working APIs: {working}/4")
    print(f"Failed APIs: {4-working}/4")
    
    if working == 0:
        print("\n❌ All APIs are failing. See fixes below.")
        suggest_fixes()
        create_working_example()
    else:
        print(f"\n✅ {working} API(s) are working correctly!")

if __name__ == "__main__":
    main() 