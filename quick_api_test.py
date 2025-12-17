#!/usr/bin/env python3
"""
Quick API Test Script
Test each API individually with clear output
"""

import sys
import traceback
from datetime import datetime

def test_airwallex():
    """Test Airwallex API"""
    print("\n" + "="*50)
    print("TESTING AIRWALLEX API")
    print("="*50)
    
    try:
        from airwallex_client import AirwallexClient
        
        client = AirwallexClient()
        
        # Test authentication
        print("Testing authentication...")
        if client.authenticate():
            print("✅ Authentication successful")
            
            # Test basic endpoints
            print("\nTesting endpoints...")
            
            # Virtual cards
            try:
                cards = client.get_virtual_cards()
                print(f"✅ Virtual cards: {len(cards)} found")
            except Exception as e:
                print(f"❌ Virtual cards failed: {e}")
            
            # Accounts
            try:
                accounts = client.get_accounts()
                print(f"✅ Accounts: {len(accounts)} found")
            except Exception as e:
                print(f"❌ Accounts failed: {e}")
            
            # Payments
            try:
                payments = client.get_payments()
                print(f"✅ Payments: {len(payments)} found")
            except Exception as e:
                print(f"❌ Payments failed: {e}")
                
        else:
            print("❌ Authentication failed")
            return False
            
    except Exception as e:
        print(f"❌ Airwallex test failed: {e}")
        traceback.print_exc()
        return False
    
    return True

def test_paypal():
    """Test PayPal API"""
    print("\n" + "="*50)
    print("TESTING PAYPAL API")
    print("="*50)
    
    try:
        from paypal_client import PayPalClient
        
        # Test with sandbox first
        client = PayPalClient(sandbox=True)
        
        # Test authentication
        print("Testing authentication (sandbox)...")
        if client.authenticate():
            print("✅ Sandbox authentication successful")
            
            # Test basic endpoints
            print("\nTesting endpoints...")
            
            # Transactions
            try:
                transactions = client.get_transactions()
                print(f"✅ Transactions: {len(transactions)} found")
            except Exception as e:
                print(f"❌ Transactions failed: {e}")
            
            # Balance
            try:
                balance = client.get_balance()
                print(f"✅ Balance: {balance}")
            except Exception as e:
                print(f"❌ Balance failed: {e}")
            
            # Orders
            try:
                orders = client.get_orders()
                print(f"✅ Orders: {len(orders)} found")
            except Exception as e:
                print(f"❌ Orders failed: {e}")
                
        else:
            print("❌ Sandbox authentication failed")
            return False
            
    except Exception as e:
        print(f"❌ PayPal test failed: {e}")
        traceback.print_exc()
        return False
    
    return True

def test_fairing():
    """Test Fairing API"""
    print("\n" + "="*50)
    print("TESTING FAIRING API")
    print("="*50)
    
    try:
        from fairing_client import FairingClient
        
        client = FairingClient()
        
        # Fairing doesn't have a separate authenticate method
        # It authenticates on each request
        print("Testing endpoints (authentication happens per request)...")
        
        # Surveys
        try:
            surveys = client.get_surveys()
            print(f"✅ Surveys: {len(surveys)} found")
        except Exception as e:
            print(f"❌ Surveys failed: {e}")
        
        # NPS Data
        try:
            nps_data = client.get_nps_data()
            print(f"✅ NPS Data: {len(nps_data)} found")
        except Exception as e:
            print(f"❌ NPS Data failed: {e}")
        
        # Customer Feedback
        try:
            feedback = client.get_customer_feedback()
            print(f"✅ Customer Feedback: {len(feedback)} found")
        except Exception as e:
            print(f"❌ Customer Feedback failed: {e}")
                
    except Exception as e:
        print(f"❌ Fairing test failed: {e}")
        traceback.print_exc()
        return False
    
    return True

def test_richpanel():
    """Test Richpanel API"""
    print("\n" + "="*50)
    print("TESTING RICHPANEL API")
    print("="*50)
    
    try:
        from richpanel_client import RichpanelClient
        
        client = RichpanelClient()
        
        # Richpanel doesn't have a separate authenticate method
        # It uses API key in headers for each request
        print("Testing endpoints (authentication happens per request)...")
        
        # Conversations
        try:
            conversations = client.get_conversations()
            print(f"✅ Conversations: {len(conversations)} found")
        except Exception as e:
            print(f"❌ Conversations failed: {e}")
        
        # Customers
        try:
            customers = client.get_customers()
            print(f"✅ Customers: {len(customers)} found")
        except Exception as e:
            print(f"❌ Customers failed: {e}")
        
        # Agents
        try:
            agents = client.get_agents()
            print(f"✅ Agents: {len(agents)} found")
        except Exception as e:
            print(f"❌ Agents failed: {e}")
                
    except Exception as e:
        print(f"❌ Richpanel test failed: {e}")
        traceback.print_exc()
        return False
    
    return True

def main():
    """Main function to run all tests"""
    print("API TESTING STARTED")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    results = {
        'airwallex': test_airwallex(),
        'paypal': test_paypal(),
        'fairing': test_fairing(),
        'richpanel': test_richpanel()
    }
    
    # Summary
    print("\n" + "="*50)
    print("TEST SUMMARY")
    print("="*50)
    
    successful = sum(1 for result in results.values() if result)
    failed = len(results) - successful
    
    for api, result in results.items():
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{api.upper():<15} {status}")
    
    print(f"\nTotal: {successful} passed, {failed} failed")
    
    if failed == 0:
        print("\n🎉 All APIs are working correctly!")
    else:
        print(f"\n⚠️  {failed} API(s) need attention. Check the errors above.")

if __name__ == "__main__":
    main() 