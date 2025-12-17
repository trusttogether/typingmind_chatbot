"""
Example usage of individual API clients
"""

import logging
from datetime import datetime
from utils import save_to_csv, save_to_json

# Import clients
from airwallex_client import AirwallexClient
from paypal_client import PayPalClient
from fairing_client import FairingClient
from richpanel_client import RichpanelClient

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def example_airwallex():
    """Example of using Airwallex client"""
    print("\n=== Airwallex Example ===")
    
    client = AirwallexClient()
    
    # Authenticate
    if client.authenticate():
        print("✅ Authenticated with Airwallex")
        
        # Get virtual cards
        cards = client.get_virtual_cards(limit=10)
        print(f"Retrieved {len(cards)} virtual cards")
        
        # Get recent payments (last 7 days)
        payments = client.get_payments(days_back=7)
        print(f"Retrieved {len(payments)} recent payments")
        
        # Save to files
        if cards:
            save_to_csv(cards, "example_airwallex_cards")
        if payments:
            save_to_csv(payments, "example_airwallex_payments")
    else:
        print("❌ Failed to authenticate with Airwallex")

def example_paypal():
    """Example of using PayPal client"""
    print("\n=== PayPal Example ===")
    
    # Use sandbox for testing
    client = PayPalClient(sandbox=True)
    
    # Authenticate
    if client.authenticate():
        print("✅ Authenticated with PayPal")
        
        # Get recent transactions (last 14 days)
        transactions = client.get_transactions(days_back=14, page_size=50)
        print(f"Retrieved {len(transactions)} transactions")
        
        # Get account balance
        balance = client.get_balance()
        print(f"Retrieved balance information")
        
        # Save to files
        if transactions:
            save_to_csv(transactions, "example_paypal_transactions")
        if balance:
            save_to_json(balance, "example_paypal_balance")
    else:
        print("❌ Failed to authenticate with PayPal")

def example_fairing():
    """Example of using Fairing client"""
    print("\n=== Fairing Example ===")
    
    client = FairingClient()
    
    # Get surveys
    surveys = client.get_surveys()
    print(f"Retrieved {len(surveys)} surveys")
    
    # Get NPS data for last 60 days
    nps_data = client.get_nps_data(days_back=60)
    print(f"Retrieved NPS data")
    
    # Get customer feedback for last 30 days
    feedback = client.get_customer_feedback(days_back=30)
    print(f"Retrieved {len(feedback)} feedback entries")
    
    # Save to files
    if surveys:
        save_to_csv(surveys, "example_fairing_surveys")
    if nps_data:
        save_to_json(nps_data, "example_fairing_nps")
    if feedback:
        save_to_csv(feedback, "example_fairing_feedback")

def example_richpanel():
    """Example of using Richpanel client"""
    print("\n=== Richpanel Example ===")
    
    client = RichpanelClient()
    
    # Get recent conversations (last 7 days)
    conversations = client.get_conversations(days_back=7, limit=20)
    print(f"Retrieved {len(conversations)} conversations")
    
    # Get agents
    agents = client.get_agents()
    print(f"Retrieved {len(agents)} agents")
    
    # Get analytics for last 30 days
    analytics = client.get_analytics(days_back=30)
    print(f"Retrieved analytics data")
    
    # Save to files
    if conversations:
        save_to_csv(conversations, "example_richpanel_conversations")
    if agents:
        save_to_csv(agents, "example_richpanel_agents")
    if analytics:
        save_to_json(analytics, "example_richpanel_analytics")

def example_custom_date_range():
    """Example of using custom date ranges"""
    print("\n=== Custom Date Range Example ===")
    
    from utils import format_date_range
    
    # Get date range for last 90 days
    date_range = format_date_range(90)
    print(f"Date range for last 90 days:")
    print(f"  Start: {date_range['start_date']}")
    print(f"  End: {date_range['end_date']}")
    
    # Use with PayPal client
    client = PayPalClient(sandbox=True)
    if client.authenticate():
        transactions = client.get_transactions(days_back=90)
        print(f"Retrieved {len(transactions)} transactions for last 90 days")
        if transactions:
            save_to_csv(transactions, "example_paypal_90days")

def example_error_handling():
    """Example of error handling"""
    print("\n=== Error Handling Example ===")
    
    client = AirwallexClient()
    
    try:
        # This might fail if credentials are invalid
        if client.authenticate():
            cards = client.get_virtual_cards()
            print(f"Successfully retrieved {len(cards)} cards")
        else:
            print("Authentication failed - this is expected if using test credentials")
    except Exception as e:
        print(f"Error occurred: {e}")
        print("This demonstrates error handling in the client")

def main():
    """Run all examples"""
    print("=" * 60)
    print("API CLIENT USAGE EXAMPLES")
    print("=" * 60)
    print(f"Timestamp: {datetime.now()}")
    print()
    
    # Run examples
    example_airwallex()
    example_paypal()
    example_fairing()
    example_richpanel()
    example_custom_date_range()
    example_error_handling()
    
    print("\n" + "=" * 60)
    print("EXAMPLES COMPLETED")
    print("=" * 60)
    print("Check the 'output' directory for generated files")
    print("Files will have 'example_' prefix to distinguish them")

if __name__ == "__main__":
    main() 