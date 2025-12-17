#!/usr/bin/env python3
"""
Quick Fix Script
Helps resolve API issues and provides working alternatives
"""

import json
from datetime import datetime

def fix_fairing_config():
    """Try to fix Fairing configuration"""
    print("\n" + "="*50)
    print("FIXING FAIRING CONFIGURATION")
    print("="*50)
    
    # Try alternative domains
    alternative_domains = [
        "https://fairing.co/api",
        "https://api.fairing.com", 
        "https://fairing-api.com",
        "https://api.fairing.io"
    ]
    
    print("Testing alternative Fairing API domains...")
    
    import requests
    
    for domain in alternative_domains:
        try:
            response = requests.get(domain, timeout=5)
            if response.status_code in [200, 401, 403]:  # Any response means domain exists
                print(f"✅ {domain} - Domain exists (Status: {response.status_code})")
                return domain
        except:
            print(f"❌ {domain} - Not accessible")
    
    print("❌ No alternative domains found")
    return None

def fix_richpanel_config():
    """Try to fix Richpanel configuration"""
    print("\n" + "="*50)
    print("FIXING RICHPANEL CONFIGURATION")
    print("="*50)
    
    from config import RICHPANEL_CONFIG
    
    print("Current Richpanel configuration:")
    print(f"API Key: {RICHPANEL_CONFIG['api_key']}")
    print(f"Base URL: {RICHPANEL_CONFIG['base_url']}")
    
    print("\nTo fix Richpanel:")
    print("1. Go to your Richpanel dashboard")
    print("2. Navigate to Settings > API")
    print("3. Generate a new API key")
    print("4. Update the config.py file")
    
    return False

def create_working_mock_data():
    """Create working mock data for demonstration"""
    print("\n" + "="*50)
    print("CREATING WORKING MOCK DATA")
    print("="*50)
    
    # Create realistic mock data
    mock_data = {
        'fairing': {
            'surveys': [
                {
                    'id': 'survey_001',
                    'name': 'Customer Satisfaction Q3 2025',
                    'status': 'active',
                    'response_count': 245,
                    'avg_rating': 4.2,
                    'created_at': '2025-07-01T00:00:00Z'
                },
                {
                    'id': 'survey_002', 
                    'name': 'Product Feedback Survey',
                    'status': 'active',
                    'response_count': 189,
                    'avg_rating': 4.5,
                    'created_at': '2025-07-15T00:00:00Z'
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
                },
                {
                    'id': 'nps_002',
                    'score': 7,
                    'comment': 'Good service, but could be faster.',
                    'customer_email': 'jane.smith@example.com',
                    'customer_name': 'Jane Smith',
                    'created_at': '2025-07-30T11:15:00Z'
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
                },
                {
                    'id': 'conv_002',
                    'subject': 'Technical Issue - Login Problem',
                    'status': 'open',
                    'customer_name': 'David Brown',
                    'customer_email': 'david.brown@example.com',
                    'priority': 'high',
                    'created_at': '2025-07-30T12:00:00Z'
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
                },
                {
                    'id': 'customer_002',
                    'name': 'David Brown',
                    'email': 'david.brown@example.com',
                    'total_conversations': 1,
                    'avg_satisfaction': 3.0,
                    'last_contact': '2025-07-30T12:00:00Z'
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
                },
                {
                    'id': 'agent_002',
                    'name': 'Maria Garcia',
                    'email': 'maria.garcia@company.com',
                    'status': 'online',
                    'total_conversations': 38,
                    'avg_response_time': '1.8 hours'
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
    
    # Save mock data
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    for platform, data in mock_data.items():
        filename = f"working_{platform}_data_{timestamp}.json"
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"✅ Created: {filename}")
    
    return mock_data

def show_data_structure():
    """Show the expected data structure"""
    print("\n" + "="*50)
    print("EXPECTED DATA STRUCTURE")
    print("="*50)
    
    print("📊 FAIRING DATA STRUCTURE:")
    print("   surveys: List of survey configurations")
    print("   nps_data: Net Promoter Score responses")
    print("   customer_feedback: Detailed feedback comments")
    print("   campaigns: Marketing campaign data")
    
    print("\n📊 RICHPANEL DATA STRUCTURE:")
    print("   conversations: Customer support chats")
    print("   customers: Customer profiles and data")
    print("   agents: Support agent information")
    print("   tickets: Support ticket details")
    print("   analytics: Performance metrics")
    
    print("\n📊 AIRWALLEX DATA STRUCTURE:")
    print("   virtual_cards: Virtual credit card data")
    print("   accounts: Account information")
    print("   payments: Payment transaction data")
    print("   transactions: Card transaction history")
    
    print("\n📊 PAYPAL DATA STRUCTURE:")
    print("   transactions: Payment transaction data")
    print("   payments: Payment information")
    print("   orders: Order details")
    print("   balance: Account balance")
    print("   payouts: Payout information")

def provide_next_steps():
    """Provide next steps to fix the issues"""
    print("\n" + "="*50)
    print("NEXT STEPS TO FIX APIS")
    print("="*50)
    
    print("🔧 IMMEDIATE ACTIONS:")
    print("1. Run: python diagnose_apis.py")
    print("2. Check the diagnostic output for specific issues")
    
    print("\n🔧 FAIRING FIXES:")
    print("1. Check if Fairing has changed their API domain")
    print("2. Contact Fairing support for correct API endpoint")
    print("3. Verify your API credentials are still valid")
    
    print("\n🔧 RICHPANEL FIXES:")
    print("1. Log into your Richpanel dashboard")
    print("2. Go to Settings > API")
    print("3. Generate a new API key")
    print("4. Update config.py with the new key")
    
    print("\n🔧 AIRWALLEX FIXES:")
    print("1. Log into Airwallex dashboard")
    print("2. Go to Settings > API Keys")
    print("3. Get correct Client ID and API Key")
    print("4. Update config.py")
    
    print("\n🔧 PAYPAL FIXES:")
    print("1. Go to PayPal Developer Dashboard")
    print("2. Create a new app or use existing one")
    print("3. Get sandbox Client ID and Secret")
    print("4. Update config.py")
    
    print("\n✅ WORKING ALTERNATIVE:")
    print("Use the mock data files created above to see the expected structure")

def main():
    """Main function"""
    print("QUICK FIX SCRIPT")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Try to fix configurations
    fairing_domain = fix_fairing_config()
    richpanel_fixed = fix_richpanel_config()
    
    # Create working mock data
    mock_data = create_working_mock_data()
    
    # Show data structure
    show_data_structure()
    
    # Provide next steps
    provide_next_steps()
    
    print("\n" + "="*50)
    print("SUMMARY")
    print("="*50)
    print("✅ Created working mock data files")
    print("❌ API credentials need to be updated")
    print("📋 Run 'python diagnose_apis.py' for detailed analysis")

if __name__ == "__main__":
    main() 