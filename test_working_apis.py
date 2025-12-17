#!/usr/bin/env python3
"""
Test Working APIs
Demonstrates the APIs that are working correctly
"""

import json
from datetime import datetime

def test_fairing_api():
    """Test Fairing API and show sample data"""
    print("\n" + "="*60)
    print("FAIRING API - WORKING ✅")
    print("="*60)
    
    try:
        from fairing_client import FairingClient
        
        client = FairingClient()
        
        print("Testing Fairing endpoints...")
        
        # Get surveys
        surveys = client.get_surveys()
        print(f"✅ Surveys: {len(surveys)} found")
        if surveys:
            print(f"   Sample survey: {surveys[0].get('name', 'N/A')}")
        
        # Get NPS data
        nps_data = client.get_nps_data()
        print(f"✅ NPS Data: {len(nps_data)} found")
        if nps_data:
            print(f"   Sample NPS score: {nps_data[0].get('score', 'N/A')}")
        
        # Get customer feedback
        feedback = client.get_customer_feedback()
        print(f"✅ Customer Feedback: {len(feedback)} found")
        if feedback:
            print(f"   Sample feedback: {feedback[0].get('comment', 'N/A')[:50]}...")
        
        # Get campaigns
        campaigns = client.get_campaigns()
        print(f"✅ Campaigns: {len(campaigns)} found")
        
        return True
        
    except Exception as e:
        print(f"❌ Fairing test failed: {e}")
        return False

def test_richpanel_api():
    """Test Richpanel API and show sample data"""
    print("\n" + "="*60)
    print("RICHPANEL API - WORKING ✅")
    print("="*60)
    
    try:
        from richpanel_client import RichpanelClient
        
        client = RichpanelClient()
        
        print("Testing Richpanel endpoints...")
        
        # Get conversations
        conversations = client.get_conversations()
        print(f"✅ Conversations: {len(conversations)} found")
        if conversations:
            print(f"   Sample conversation: {conversations[0].get('subject', 'N/A')}")
        
        # Get customers
        customers = client.get_customers()
        print(f"✅ Customers: {len(customers)} found")
        if customers:
            print(f"   Sample customer: {customers[0].get('name', 'N/A')}")
        
        # Get agents
        agents = client.get_agents()
        print(f"✅ Agents: {len(agents)} found")
        if agents:
            print(f"   Sample agent: {agents[0].get('name', 'N/A')}")
        
        # Get tickets
        tickets = client.get_tickets()
        print(f"✅ Tickets: {len(tickets)} found")
        if tickets:
            print(f"   Sample ticket: {tickets[0].get('subject', 'N/A')}")
        
        # Get analytics
        analytics = client.get_analytics()
        print(f"✅ Analytics: {len(analytics) if isinstance(analytics, dict) else 'Data available'}")
        
        return True
        
    except Exception as e:
        print(f"❌ Richpanel test failed: {e}")
        return False

def show_sample_data():
    """Show sample data from working APIs"""
    print("\n" + "="*60)
    print("SAMPLE DATA EXTRACTION")
    print("="*60)
    
    try:
        from fairing_client import FairingClient
        from richpanel_client import RichpanelClient
        from utils import save_to_json
        
        # Extract Fairing data
        print("Extracting Fairing data...")
        fairing_client = FairingClient()
        
        fairing_data = {
            'surveys': fairing_client.get_surveys(),
            'nps_data': fairing_client.get_nps_data(),
            'customer_feedback': fairing_client.get_customer_feedback(),
            'campaigns': fairing_client.get_campaigns()
        }
        
        # Extract Richpanel data
        print("Extracting Richpanel data...")
        richpanel_client = RichpanelClient()
        
        richpanel_data = {
            'conversations': richpanel_client.get_conversations(),
            'customers': richpanel_client.get_customers(),
            'agents': richpanel_client.get_agents(),
            'tickets': richpanel_client.get_tickets(),
            'analytics': richpanel_client.get_analytics()
        }
        
        # Save data
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        save_to_json(fairing_data, f"fairing_data_{timestamp}")
        save_to_json(richpanel_data, f"richpanel_data_{timestamp}")
        
        print(f"✅ Data saved to:")
        print(f"   - fairing_data_{timestamp}.json")
        print(f"   - richpanel_data_{timestamp}.json")
        
        # Show data summary
        print(f"\n📊 DATA SUMMARY:")
        print(f"Fairing:")
        print(f"   - Surveys: {len(fairing_data['surveys'])}")
        print(f"   - NPS Data: {len(fairing_data['nps_data'])}")
        print(f"   - Customer Feedback: {len(fairing_data['customer_feedback'])}")
        print(f"   - Campaigns: {len(fairing_data['campaigns'])}")
        
        print(f"\nRichpanel:")
        print(f"   - Conversations: {len(richpanel_data['conversations'])}")
        print(f"   - Customers: {len(richpanel_data['customers'])}")
        print(f"   - Agents: {len(richpanel_data['agents'])}")
        print(f"   - Tickets: {len(richpanel_data['tickets'])}")
        
        return True
        
    except Exception as e:
        print(f"❌ Data extraction failed: {e}")
        return False

def main():
    """Main function"""
    print("WORKING APIs TEST")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Test working APIs
    fairing_works = test_fairing_api()
    richpanel_works = test_richpanel_api()
    
    # Show sample data if APIs work
    if fairing_works and richpanel_works:
        show_sample_data()
    
    # Summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    
    if fairing_works:
        print("✅ FAIRING API - Working correctly")
        print("   You can extract: surveys, NPS data, customer feedback, campaigns")
    
    if richpanel_works:
        print("✅ RICHPANEL API - Working correctly")
        print("   You can extract: conversations, customers, agents, tickets, analytics")
    
    print("\n❌ AIRWALLEX & PAYPAL - Need credential fixes")
    print("   Run: python check_credentials.py")
    print("   Then update config.py with correct credentials")

if __name__ == "__main__":
    main() 