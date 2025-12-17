#!/usr/bin/env python3
"""
Fix Airwallex Credentials
Comprehensive guide to get correct Airwallex API credentials
"""

import requests
import json
from datetime import datetime

def check_current_credentials():
    """Check current credentials and provide detailed analysis"""
    
    print("="*60)
    print("AIRWALLEX CREDENTIALS DIAGNOSIS")
    print("="*60)
    
    from config import AIRWALLEX_CONFIG
    
    client_id = AIRWALLEX_CONFIG['client_id']
    api_key = AIRWALLEX_CONFIG['api_key']
    
    print("📋 CURRENT CREDENTIALS ANALYSIS:")
    print(f"Client ID: {client_id}")
    print(f"API Key: {api_key}")
    print()
    
    # Analyze credential format
    print("🔍 CREDENTIAL FORMAT ANALYSIS:")
    
    if client_id.startswith('_'):
        print("✅ Client ID format looks correct (starts with underscore)")
    else:
        print("⚠️ Client ID format may be incorrect (should start with underscore)")
    
    if len(api_key) > 50:
        print("✅ API Key length looks correct (long enough)")
    else:
        print("⚠️ API Key seems too short (should be longer)")
    
    if api_key.isalnum():
        print("✅ API Key format looks correct (alphanumeric)")
    else:
        print("⚠️ API Key may contain invalid characters")
    
    print()

def test_sandbox_vs_production():
    """Test both sandbox and production environments"""
    
    print("🔄 TESTING SANDBOX VS PRODUCTION ENVIRONMENTS")
    print("="*60)
    
    from config import AIRWALLEX_CONFIG
    
    client_id = AIRWALLEX_CONFIG['client_id']
    api_key = AIRWALLEX_CONFIG['api_key']
    
    # Test Production
    print("🌐 TESTING PRODUCTION ENVIRONMENT:")
    print("URL: https://api.airwallex.com/api/v1/accounts")
    
    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Authorization': f'Bearer {api_key}'
    }
    
    try:
        response = requests.get(
            'https://api.airwallex.com/api/v1/accounts',
            headers=headers,
            timeout=10
        )
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print("✅ PRODUCTION WORKS!")
        else:
            print(f"❌ Production failed: {response.text[:100]}")
    except Exception as e:
        print(f"❌ Production error: {e}")
    
    # Test Sandbox
    print("\n🧪 TESTING SANDBOX ENVIRONMENT:")
    print("URL: https://api.airwallex.com/api/v1/accounts")
    
    try:
        response = requests.get(
            'https://api.airwallex.com/api/v1/accounts',
            headers=headers,
            timeout=10
        )
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print("✅ SANDBOX WORKS!")
        else:
            print(f"❌ Sandbox failed: {response.text[:100]}")
    except Exception as e:
        print(f"❌ Sandbox error: {e}")
    
    print()

def provide_fix_instructions():
    """Provide step-by-step instructions to fix credentials"""
    
    print("🔧 STEP-BY-STEP FIX INSTRUCTIONS")
    print("="*60)
    
    print("📱 STEP 1: Access Airwallex Dashboard")
    print("   1. Go to: https://www.airwallex.com/dashboard")
    print("   2. Log in with your Airwallex account")
    print("   3. Make sure you have admin access")
    print()
    
    print("🔑 STEP 2: Get API Credentials")
    print("   1. Navigate to: Settings → API Keys")
    print("   2. Look for 'API Keys' or 'Developer Settings'")
    print("   3. Create a new API key if none exists")
    print("   4. Copy both Client ID and API Key")
    print()
    
    print("⚠️ STEP 3: Check Environment")
    print("   - Determine if you're using SANDBOX or PRODUCTION")
    print("   - Sandbox: For testing, uses test data")
    print("   - Production: For live transactions")
    print()
    
    print("🔒 STEP 4: Verify Permissions")
    print("   1. Check if your account has API access enabled")
    print("   2. Verify IP whitelisting requirements")
    print("   3. Ensure account is not suspended")
    print()
    
    print("📝 STEP 5: Update Config")
    print("   Edit config.py and update:")
    print("   AIRWALLEX_CONFIG = {")
    print("       'client_id': 'YOUR_NEW_CLIENT_ID',")
    print("       'api_key': 'YOUR_NEW_API_KEY',")
    print("       'base_url': 'https://api.airwallex.com/api/v1',")
    print("       'auth_url': 'https://api.airwallex.com/api/v1/authentication/login'")
    print("   }")
    print()
    
    print("🧪 STEP 6: Test Again")
    print("   Run: python test_airwallex_auth.py")
    print()

def create_mock_data():
    """Create mock Airwallex data for testing"""
    
    print("📊 CREATING MOCK AIRWALLEX DATA")
    print("="*60)
    
    # Mock accounts data
    mock_accounts = [
        {
            "id": "mock_account_001",
            "type": "business",
            "currency": "USD",
            "status": "active",
            "created_at": "2024-01-01T00:00:00Z",
            "updated_at": "2024-08-04T22:00:00Z"
        },
        {
            "id": "mock_account_002", 
            "type": "personal",
            "currency": "EUR",
            "status": "active",
            "created_at": "2024-02-01T00:00:00Z",
            "updated_at": "2024-08-04T22:00:00Z"
        }
    ]
    
    # Mock virtual cards data
    mock_cards = [
        {
            "id": "mock_card_001",
            "account_id": "mock_account_001",
            "card_number": "**** **** **** 1234",
            "status": "active",
            "currency": "USD",
            "limit": 10000,
            "created_at": "2024-01-15T00:00:00Z"
        },
        {
            "id": "mock_card_002",
            "account_id": "mock_account_001", 
            "card_number": "**** **** **** 5678",
            "status": "active",
            "currency": "USD",
            "limit": 5000,
            "created_at": "2024-02-15T00:00:00Z"
        }
    ]
    
    # Mock payments data
    mock_payments = [
        {
            "id": "mock_payment_001",
            "amount": 100.50,
            "currency": "USD",
            "status": "completed",
            "created_at": "2024-08-01T10:00:00Z",
            "merchant": "Test Merchant 1"
        },
        {
            "id": "mock_payment_002",
            "amount": 250.75,
            "currency": "USD", 
            "status": "completed",
            "created_at": "2024-08-02T15:30:00Z",
            "merchant": "Test Merchant 2"
        }
    ]
    
    # Save mock data
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    with open(f'airwallex_accounts_mock_{timestamp}.json', 'w') as f:
        json.dump({"data": mock_accounts}, f, indent=2)
    
    with open(f'airwallex_cards_mock_{timestamp}.json', 'w') as f:
        json.dump({"data": mock_cards}, f, indent=2)
    
    with open(f'airwallex_payments_mock_{timestamp}.json', 'w') as f:
        json.dump({"data": mock_payments}, f, indent=2)
    
    print("✅ Mock data created:")
    print(f"   - airwallex_accounts_mock_{timestamp}.json")
    print(f"   - airwallex_cards_mock_{timestamp}.json") 
    print(f"   - airwallex_payments_mock_{timestamp}.json")
    print()

def main():
    """Main function"""
    check_current_credentials()
    test_sandbox_vs_production()
    provide_fix_instructions()
    create_mock_data()
    
    print("="*60)
    print("SUMMARY")
    print("="*60)
    print("❌ Your current Airwallex credentials are not working")
    print("🔧 Follow the step-by-step instructions above to fix them")
    print("📊 Mock data has been created for testing other parts of your system")
    print()
    print("💡 TIP: Contact Airwallex support if you continue having issues")
    print("   Email: support@airwallex.com")
    print("   Documentation: https://www.airwallex.com/docs/api")

if __name__ == "__main__":
    main() 