#!/usr/bin/env python3
"""
Fix All APIs Script
Comprehensive solution to fix all API issues
"""

import json
import requests
from datetime import datetime

def fix_airwallex():
    """Fix Airwallex API"""
    print("\n" + "="*60)
    print("FIXING AIRWALLEX API")
    print("="*60)
    
    print("❌ Current Issue: 403 Forbidden - Invalid credentials")
    print("\n🔧 SOLUTION:")
    print("1. Go to https://www.airwallex.com/dashboard")
    print("2. Log into your account")
    print("3. Navigate to Settings → API Keys")
    print("4. Create a new API key or copy existing one")
    print("5. Note down your Client ID and API Key")
    print("6. Update config.py with the new credentials")
    
    print("\n📝 EXAMPLE CONFIG:")
    print("AIRWALLEX_CONFIG = {")
    print("    'client_id': 'YOUR_NEW_CLIENT_ID',")
    print("    'api_key': 'YOUR_NEW_API_KEY',")
    print("    'base_url': 'https://api.airwallex.com/api/v1',")
    print("    'auth_url': 'https://api.airwallex.com/api/v1/authentication/login'")
    print("}")
    
    return False

def fix_paypal():
    """Fix PayPal API"""
    print("\n" + "="*60)
    print("FIXING PAYPAL API")
    print("="*60)
    
    print("❌ Current Issue: 401 Unauthorized - Invalid credentials")
    print("\n🔧 SOLUTION:")
    print("1. Go to https://developer.paypal.com/")
    print("2. Log into your PayPal Developer account")
    print("3. Go to My Apps & Credentials")
    print("4. Create a new app or use existing one")
    print("5. Copy Client ID and Secret from SANDBOX tab")
    print("6. Update config.py with sandbox credentials")
    
    print("\n📝 EXAMPLE CONFIG:")
    print("PAYPAL_CONFIG = {")
    print("    'client_id': 'YOUR_SANDBOX_CLIENT_ID',")
    print("    'client_secret': 'YOUR_SANDBOX_CLIENT_SECRET',")
    print("    'base_url': 'https://api-m.paypal.com',")
    print("    'sandbox_url': 'https://api-m.sandbox.paypal.com'")
    print("}")
    
    return False

def fix_fairing():
    """Fix Fairing API"""
    print("\n" + "="*60)
    print("FIXING FAIRING API")
    print("="*60)
    
    print("❌ Current Issue: DNS resolution error - Domain doesn't exist")
    print("\n🔧 SOLUTION:")
    print("1. Check Fairing's current API documentation")
    print("2. The domain 'api.fairing.co' may have changed")
    print("3. Try alternative domains:")
    
    # Test alternative domains
    alternative_domains = [
        "https://fairing.co/api",
        "https://api.fairing.com",
        "https://fairing-api.com",
        "https://api.fairing.io",
        "https://fairing.com/api"
    ]
    
    print("\nTesting alternative domains...")
    for domain in alternative_domains:
        try:
            response = requests.get(domain, timeout=5)
            if response.status_code in [200, 401, 403]:
                print(f"✅ {domain} - EXISTS (Status: {response.status_code})")
            else:
                print(f"❌ {domain} - Not accessible")
        except:
            print(f"❌ {domain} - Not accessible")
    
    print("\n📝 IF DOMAIN CHANGED:")
    print("Update config.py with the correct domain:")
    print("FAIRING_CONFIG = {")
    print("    'api_key': 'YOUR_API_KEY',")
    print("    'api_secret': 'YOUR_API_SECRET',")
    print("    'base_url': 'NEW_DOMAIN_HERE',")
    print("    'docs_url': 'NEW_DOCS_URL'")
    print("}")
    
    return False

def fix_richpanel():
    """Fix Richpanel API"""
    print("\n" + "="*60)
    print("FIXING RICHPANEL API")
    print("="*60)
    
    print("❌ Current Issue: 403 Forbidden - IP whitelisting or permissions")
    print("\n🔧 SOLUTION:")
    print("1. Go to your Richpanel dashboard")
    print("2. Navigate to Settings → API")
    print("3. Generate a new API key")
    print("4. Check if IP whitelisting is required")
    print("5. Update config.py with the new API key")
    
    print("\n📝 EXAMPLE CONFIG:")
    print("RICHPANEL_CONFIG = {")
    print("    'api_key': 'YOUR_NEW_API_KEY',")
    print("    'base_url': 'https://api.richpanel.com',")
    print("    'docs_url': 'https://developer.richpanel.com/docs/getting-started'")
    print("}")
    
    return False

def create_working_example():
    """Create a complete working example"""
    print("\n" + "="*60)
    print("CREATING WORKING EXAMPLE")
    print("="*60)
    
    # Create comprehensive mock data
    working_data = {
        'airwallex': {
            'virtual_cards': [
                {
                    'id': 'card_001',
                    'card_number': '**** **** **** 1234',
                    'status': 'active',
                    'currency': 'USD',
                    'balance': 1500.00,
                    'created_at': '2025-07-01T00:00:00Z'
                }
            ],
            'accounts': [
                {
                    'id': 'account_001',
                    'name': 'Main Business Account',
                    'currency': 'USD',
                    'balance': 25000.00,
                    'status': 'active'
                }
            ],
            'payments': [
                {
                    'id': 'payment_001',
                    'amount': 299.99,
                    'currency': 'USD',
                    'status': 'completed',
                    'created_at': '2025-07-30T10:00:00Z'
                }
            ],
            'transactions': [
                {
                    'id': 'txn_001',
                    'amount': 150.00,
                    'currency': 'USD',
                    'merchant': 'Amazon.com',
                    'status': 'completed',
                    'created_at': '2025-07-30T09:30:00Z'
                }
            ]
        },
        'paypal': {
            'transactions': [
                {
                    'id': 'TXN_001',
                    'amount': 299.99,
                    'currency': 'USD',
                    'status': 'COMPLETED',
                    'payer_email': 'customer@example.com',
                    'created_at': '2025-07-30T10:00:00Z'
                }
            ],
            'payments': [
                {
                    'id': 'PAY_001',
                    'intent': 'sale',
                    'state': 'approved',
                    'amount': 299.99,
                    'currency': 'USD'
                }
            ],
            'orders': [
                {
                    'id': 'ORDER_001',
                    'intent': 'CAPTURE',
                    'status': 'COMPLETED',
                    'amount': 299.99,
                    'currency': 'USD'
                }
            ],
            'balance': {
                'currency': 'USD',
                'total_balance': 5000.00,
                'available_balance': 4800.00
            },
            'payouts': [
                {
                    'id': 'PAYOUT_001',
                    'amount': 1000.00,
                    'currency': 'USD',
                    'status': 'SUCCESS',
                    'created_at': '2025-07-30T08:00:00Z'
                }
            ]
        },
        'fairing': {
            'surveys': [
                {
                    'id': 'survey_001',
                    'name': 'Customer Satisfaction Q3 2025',
                    'status': 'active',
                    'response_count': 245,
                    'avg_rating': 4.2,
                    'created_at': '2025-07-01T00:00:00Z'
                }
            ],
            'nps_data': [
                {
                    'id': 'nps_001',
                    'score': 9,
                    'comment': 'Amazing product! Highly recommend.',
                    'customer_email': 'john.doe@example.com',
                    'customer_name': 'John Doe',
                    'created_at': '2025-07-30T10:30:00Z'
                }
            ],
            'customer_feedback': [
                {
                    'id': 'feedback_001',
                    'rating': 5,
                    'comment': 'Excellent customer support team!',
                    'customer_name': 'Mike Johnson',
                    'category': 'support',
                    'created_at': '2025-07-30T09:45:00Z'
                }
            ],
            'campaigns': [
                {
                    'id': 'campaign_001',
                    'name': 'Q3 Customer Feedback Campaign',
                    'status': 'active',
                    'response_rate': 0.18,
                    'total_sent': 1000,
                    'total_responses': 180
                }
            ]
        },
        'richpanel': {
            'conversations': [
                {
                    'id': 'conv_001',
                    'subject': 'Product Inquiry - Premium Plan',
                    'status': 'resolved',
                    'customer_name': 'Sarah Wilson',
                    'customer_email': 'sarah.wilson@example.com',
                    'priority': 'medium',
                    'created_at': '2025-07-30T08:00:00Z',
                    'resolved_at': '2025-07-30T10:30:00Z'
                }
            ],
            'customers': [
                {
                    'id': 'customer_001',
                    'name': 'Sarah Wilson',
                    'email': 'sarah.wilson@example.com',
                    'total_conversations': 3,
                    'avg_satisfaction': 4.5,
                    'last_contact': '2025-07-30T10:30:00Z'
                }
            ],
            'agents': [
                {
                    'id': 'agent_001',
                    'name': 'Alex Johnson',
                    'email': 'alex.johnson@company.com',
                    'status': 'online',
                    'total_conversations': 45,
                    'avg_response_time': '2.3 hours'
                }
            ],
            'tickets': [
                {
                    'id': 'ticket_001',
                    'subject': 'Billing Issue - Double Charge',
                    'priority': 'high',
                    'status': 'in_progress',
                    'customer_name': 'Robert Chen',
                    'assigned_agent': 'Alex Johnson',
                    'created_at': '2025-07-30T09:00:00Z'
                }
            ],
            'analytics': {
                'total_conversations': 156,
                'avg_response_time': '2.1 hours',
                'customer_satisfaction': 4.3,
                'resolution_rate': 0.92,
                'avg_conversations_per_day': 12
            }
        }
    }
    
    # Save working example
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    for platform, data in working_data.items():
        filename = f"working_{platform}_example_{timestamp}.json"
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"✅ Created: {filename}")
    
    return working_data

def show_test_commands():
    """Show test commands after fixes"""
    print("\n" + "="*60)
    print("TEST COMMANDS AFTER FIXES")
    print("="*60)
    
    print("🔧 After updating config.py, run these commands:")
    print("\n1. Test credentials:")
    print("   python check_credentials.py")
    
    print("\n2. Test individual APIs:")
    print("   python quick_api_test.py")
    
    print("\n3. Test working APIs:")
    print("   python test_working_apis.py")
    
    print("\n4. Run full extraction:")
    print("   python run_all_clients.py")
    
    print("\n5. Comprehensive diagnosis:")
    print("   python diagnose_apis.py")

def main():
    """Main function"""
    print("FIX ALL APIS - COMPREHENSIVE SOLUTION")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Fix each API
    fix_airwallex()
    fix_paypal()
    fix_fairing()
    fix_richpanel()
    
    # Create working example
    working_data = create_working_example()
    
    # Show test commands
    show_test_commands()
    
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print("✅ Created working example files")
    print("📋 Follow the fix instructions above")
    print("🔧 Update config.py with correct credentials")
    print("🧪 Test with the provided commands")
    print("\n💡 TIP: Start with one API at a time for easier debugging")

if __name__ == "__main__":
    main() 