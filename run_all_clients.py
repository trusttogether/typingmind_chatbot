"""
Master script to run all API clients and extract data from all platforms
"""

import logging
import sys
import os
from datetime import datetime
from typing import List, Dict

# Import all clients
from airwallex_client import AirwallexClient
from paypal_client import PayPalClient
from fairing_client import FairingClient
from richpanel_client import RichpanelClient

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'data_extraction_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class DataExtractor:
    """Master class to run all data extraction clients"""
    
    def __init__(self):
        self.clients = {
            'airwallex': AirwallexClient(),
            'paypal': PayPalClient(sandbox=False),  # Set to True for sandbox testing
            'fairing': FairingClient(),
            'richpanel': RichpanelClient()
        }
        self.results = {}
    
    def run_airwallex_extraction(self) -> Dict:
        """Run Airwallex data extraction"""
        logger.info("Starting Airwallex data extraction...")
        try:
            client = self.clients['airwallex']
            
            # Authenticate
            if not client.authenticate():
                logger.error("Failed to authenticate with Airwallex")
                return {'status': 'failed', 'error': 'Authentication failed'}
            
            # Extract data
            data = {
                'virtual_cards': client.get_virtual_cards(),
                'accounts': client.get_accounts(),
                'payments': client.get_payments()
            }
            
            # Get transactions for virtual cards
            all_transactions = []
            if data['virtual_cards']:
                for card in data['virtual_cards'][:5]:  # Limit to avoid rate limits
                    card_id = card.get('id')
                    if card_id:
                        transactions = client.get_card_transactions(card_id)
                        all_transactions.extend(transactions)
            
            data['transactions'] = all_transactions
            
            logger.info("Airwallex data extraction completed successfully")
            return {'status': 'success', 'data': data}
            
        except Exception as e:
            logger.error(f"Airwallex extraction failed: {e}")
            return {'status': 'failed', 'error': str(e)}
    
    def run_paypal_extraction(self) -> Dict:
        """Run PayPal data extraction"""
        logger.info("Starting PayPal data extraction...")
        try:
            client = self.clients['paypal']
            
            # Authenticate
            if not client.authenticate():
                logger.error("Failed to authenticate with PayPal")
                return {'status': 'failed', 'error': 'Authentication failed'}
            
            # Extract data
            data = {
                'transactions': client.get_transactions(),
                'payments': client.get_payments(),
                'orders': client.get_orders(),
                'balance': client.get_balance(),
                'payouts': client.get_payouts(),
                'webhooks': client.get_webhooks()
            }
            
            logger.info("PayPal data extraction completed successfully")
            return {'status': 'success', 'data': data}
            
        except Exception as e:
            logger.error(f"PayPal extraction failed: {e}")
            return {'status': 'failed', 'error': str(e)}
    
    def run_fairing_extraction(self) -> Dict:
        """Run Fairing data extraction"""
        logger.info("Starting Fairing data extraction...")
        try:
            client = self.clients['fairing']
            
            # Extract data
            data = {
                'surveys': client.get_surveys(),
                'nps_data': client.get_nps_data(),
                'customer_feedback': client.get_customer_feedback(),
                'campaigns': client.get_campaigns()
            }
            
            # Get responses for surveys
            all_survey_responses = []
            if data['surveys']:
                for survey in data['surveys'][:5]:  # Limit to avoid rate limits
                    survey_id = survey.get('id')
                    if survey_id:
                        responses = client.get_survey_responses(survey_id)
                        all_survey_responses.extend(responses)
            
            data['survey_responses'] = all_survey_responses
            
            # Get responses for campaigns
            all_campaign_responses = []
            if data['campaigns']:
                for campaign in data['campaigns'][:5]:  # Limit to avoid rate limits
                    campaign_id = campaign.get('id')
                    if campaign_id:
                        responses = client.get_campaign_responses(campaign_id)
                        all_campaign_responses.extend(responses)
            
            data['campaign_responses'] = all_campaign_responses
            
            logger.info("Fairing data extraction completed successfully")
            return {'status': 'success', 'data': data}
            
        except Exception as e:
            logger.error(f"Fairing extraction failed: {e}")
            return {'status': 'failed', 'error': str(e)}
    
    def run_richpanel_extraction(self) -> Dict:
        """Run Richpanel data extraction"""
        logger.info("Starting Richpanel data extraction...")
        try:
            client = self.clients['richpanel']
            
            # Extract data
            data = {
                'conversations': client.get_conversations(),
                'customers': client.get_customers(),
                'agents': client.get_agents(),
                'tickets': client.get_tickets(),
                'tags': client.get_tags(),
                'teams': client.get_teams(),
                'analytics': client.get_analytics(),
                'conversation_metrics': client.get_conversation_metrics()
            }
            
            # Get detailed conversation information
            all_conversation_details = []
            all_messages = []
            if data['conversations']:
                for conversation in data['conversations'][:10]:  # Limit to avoid rate limits
                    conversation_id = conversation.get('id')
                    if conversation_id:
                        details = client.get_conversation_details(conversation_id)
                        if details:
                            all_conversation_details.append(details)
                        
                        messages = client.get_messages(conversation_id)
                        all_messages.extend(messages)
            
            data['conversation_details'] = all_conversation_details
            data['messages'] = all_messages
            
            # Get detailed ticket information
            all_ticket_details = []
            if data['tickets']:
                for ticket in data['tickets'][:10]:  # Limit to avoid rate limits
                    ticket_id = ticket.get('id')
                    if ticket_id:
                        details = client.get_ticket_details(ticket_id)
                        if details:
                            all_ticket_details.append(details)
            
            data['ticket_details'] = all_ticket_details
            
            logger.info("Richpanel data extraction completed successfully")
            return {'status': 'success', 'data': data}
            
        except Exception as e:
            logger.error(f"Richpanel extraction failed: {e}")
            return {'status': 'failed', 'error': str(e)}
    
    def run_all_extractions(self) -> Dict:
        """Run data extraction for all platforms"""
        logger.info("Starting data extraction for all platforms...")
        
        results = {
            'airwallex': self.run_airwallex_extraction(),
            'paypal': self.run_paypal_extraction(),
            'fairing': self.run_fairing_extraction(),
            'richpanel': self.run_richpanel_extraction()
        }
        
        # Summary
        successful = sum(1 for result in results.values() if result['status'] == 'success')
        failed = len(results) - successful
        
        logger.info(f"Data extraction completed. Successful: {successful}, Failed: {failed}")
        
        return results
    
    def save_results(self, results: Dict):
        """Save all results to files"""
        from utils import save_to_csv, save_to_json
        
        for platform, result in results.items():
            if result['status'] == 'success':
                data = result['data']
                
                # Save each data type separately
                for data_type, data_list in data.items():
                    if isinstance(data_list, list) and data_list:
                        save_to_csv(data_list, f"{platform}_{data_type}")
                        save_to_json(data_list, f"{platform}_{data_type}")
                    elif isinstance(data_list, dict) and data_list:
                        save_to_json(data_list, f"{platform}_{data_type}")
            else:
                logger.error(f"{platform}: {result.get('error', 'Unknown error')}")

def main():
    """Main function"""
    extractor = DataExtractor()
    
    # Run all extractions
    results = extractor.run_all_extractions()
    
    # Save results
    extractor.save_results(results)
    
    # Print summary
    print("\n" + "="*50)
    print("DATA EXTRACTION SUMMARY")
    print("="*50)
    
    for platform, result in results.items():
        status = "✅ SUCCESS" if result['status'] == 'success' else "❌ FAILED"
        print(f"{platform.upper():<15} {status}")
        if result['status'] == 'failed':
            print(f"  Error: {result.get('error', 'Unknown error')}")
    
    print("="*50)
    print("Check the 'output' directory for extracted data files")
    print("Check the log file for detailed information")

if __name__ == "__main__":
    main() 