"""
Airwallex API Client
Pulls data from Airwallex virtual credit card platform
"""

import json
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import base64

from config import AIRWALLEX_CONFIG
from utils import APIHelper, save_to_csv, save_to_json, format_date_range, validate_response

logger = logging.getLogger(__name__)

class AirwallexClient:
    """Client for Airwallex API"""
    
    def __init__(self):
        self.config = AIRWALLEX_CONFIG
        self.api_helper = APIHelper()
        self.access_token = None
        self.headers = {
            'Content-Type': 'application/json',
            'x-client-id': self.config['client_id']
        }
    
    def authenticate(self) -> bool:
        """
        Authenticate with Airwallex API
        """
        try:
            # Create auth payload
            auth_payload = {
                "client_id": self.config['client_id'],
                "client_secret": self.config['api_key'],
                "grant_type": "client_credentials"
            }
            
            # Get access token
            response = self.api_helper.make_request(
                'POST',
                self.config['auth_url'],
                headers=self.headers,
                json_data=auth_payload
            )
            
            if response and 'token' in response:
                self.access_token = response['token']
                self.headers['Authorization'] = f'Bearer {self.access_token}'
                logger.info("Successfully authenticated with Airwallex")
                return True
            else:
                logger.error(f"Authentication failed: {response}")
                return False
                
        except Exception as e:
            logger.error(f"Authentication error: {e}")
            return False
    
    def get_virtual_cards(self, limit: int = 100) -> List[Dict]:
        """
        Get virtual credit cards
        """
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            url = f"{self.config['base_url']}/virtual-cards"
            params = {'limit': limit}
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=self.headers,
                params=params
            )
            
            if response and 'data' in response:
                logger.info(f"Retrieved {len(response['data'])} virtual cards")
                return response['data']
            else:
                logger.error(f"Failed to get virtual cards: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting virtual cards: {e}")
            return []
    
    def get_card_transactions(self, card_id: str, days_back: int = 30) -> List[Dict]:
        """
        Get transactions for a specific virtual card
        """
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            date_range = format_date_range(days_back)
            url = f"{self.config['base_url']}/virtual-cards/{card_id}/transactions"
            params = {
                'from': date_range['start_datetime'],
                'to': date_range['end_datetime']
            }
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=self.headers,
                params=params
            )
            
            if response and 'data' in response:
                logger.info(f"Retrieved {len(response['data'])} transactions for card {card_id}")
                return response['data']
            else:
                logger.error(f"Failed to get transactions: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting card transactions: {e}")
            return []
    
    def get_accounts(self) -> List[Dict]:
        """
        Get account information
        """
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            url = f"{self.config['base_url']}/accounts"
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=self.headers
            )
            
            if response and 'data' in response:
                logger.info(f"Retrieved {len(response['data'])} accounts")
                return response['data']
            else:
                logger.error(f"Failed to get accounts: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting accounts: {e}")
            return []
    
    def get_balances(self, account_id: str) -> List[Dict]:
        """
        Get balance information for an account
        """
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            url = f"{self.config['base_url']}/accounts/{account_id}/balances"
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=self.headers
            )
            
            if response and 'data' in response:
                logger.info(f"Retrieved balance for account {account_id}")
                return response['data']
            else:
                logger.error(f"Failed to get balances: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting balances: {e}")
            return []
    
    def get_payments(self, days_back: int = 30) -> List[Dict]:
        """
        Get payment information
        """
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            date_range = format_date_range(days_back)
            url = f"{self.config['base_url']}/payments"
            params = {
                'from': date_range['start_datetime'],
                'to': date_range['end_datetime']
            }
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=self.headers,
                params=params
            )
            
            if response and 'data' in response:
                logger.info(f"Retrieved {len(response['data'])} payments")
                return response['data']
            else:
                logger.error(f"Failed to get payments: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting payments: {e}")
            return []

def main():
    """
    Main function to run Airwallex data extraction
    """
    client = AirwallexClient()
    
    # Authenticate
    if not client.authenticate():
        logger.error("Failed to authenticate with Airwallex")
        return
    
    # Get virtual cards
    logger.info("Fetching virtual cards...")
    virtual_cards = client.get_virtual_cards()
    if virtual_cards:
        save_to_csv(virtual_cards, "airwallex_virtual_cards")
        save_to_json(virtual_cards, "airwallex_virtual_cards")
    
    # Get accounts
    logger.info("Fetching accounts...")
    accounts = client.get_accounts()
    if accounts:
        save_to_csv(accounts, "airwallex_accounts")
        save_to_json(accounts, "airwallex_accounts")
    
    # Get payments
    logger.info("Fetching payments...")
    payments = client.get_payments()
    if payments:
        save_to_csv(payments, "airwallex_payments")
        save_to_json(payments, "airwallex_payments")
    
    # Get transactions for each virtual card
    if virtual_cards:
        logger.info("Fetching transactions for virtual cards...")
        all_transactions = []
        for card in virtual_cards[:5]:  # Limit to first 5 cards to avoid rate limits
            card_id = card.get('id')
            if card_id:
                transactions = client.get_card_transactions(card_id)
                all_transactions.extend(transactions)
        
        if all_transactions:
            save_to_csv(all_transactions, "airwallex_transactions")
            save_to_json(all_transactions, "airwallex_transactions")
    
    logger.info("Airwallex data extraction completed")

if __name__ == "__main__":
    main() 