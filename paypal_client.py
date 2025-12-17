"""
PayPal API Client
Pulls data from PayPal payment platform
"""

import json
import logging
import base64
from datetime import datetime, timedelta
from typing import Dict, List, Optional

from config import PAYPAL_CONFIG
from utils import APIHelper, save_to_csv, save_to_json, format_date_range, validate_response

logger = logging.getLogger(__name__)

class PayPalClient:
    """Client for PayPal API"""
    
    def __init__(self, sandbox: bool = False):
        self.config = PAYPAL_CONFIG
        self.base_url = self.config['sandbox_url'] if sandbox else self.config['base_url']
        self.api_helper = APIHelper()
        self.access_token = None
        self.headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
    
    def authenticate(self) -> bool:
        """
        Authenticate with PayPal API using OAuth 2.0
        """
        try:
            # Create Basic Auth header
            credentials = f"{self.config['client_id']}:{self.config['client_secret']}"
            encoded_credentials = base64.b64encode(credentials.encode()).decode()
            
            auth_headers = {
                'Authorization': f'Basic {encoded_credentials}',
                'Content-Type': 'application/x-www-form-urlencoded'
            }
            
            auth_data = {
                'grant_type': 'client_credentials'
            }
            
            # Get access token
            response = self.api_helper.make_request(
                'POST',
                f"{self.base_url}/v1/oauth2/token",
                headers=auth_headers,
                data=auth_data
            )
            
            if response and 'access_token' in response:
                self.access_token = response['access_token']
                self.headers['Authorization'] = f'Bearer {self.access_token}'
                logger.info("Successfully authenticated with PayPal")
                return True
            else:
                logger.error(f"Authentication failed: {response}")
                return False
                
        except Exception as e:
            logger.error(f"Authentication error: {e}")
            return False
    
    def get_transactions(self, days_back: int = 30, page_size: int = 100) -> List[Dict]:
        """
        Get PayPal transactions
        """
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            date_range = format_date_range(days_back)
            url = f"{self.base_url}/v1/reporting/transactions"
            params = {
                'start_date': date_range['start_datetime'],
                'end_date': date_range['end_datetime'],
                'page_size': page_size,
                'fields': 'all'
            }
            
            all_transactions = []
            next_page_token = None
            
            while True:
                if next_page_token:
                    params['page'] = next_page_token
                
                response = self.api_helper.make_request(
                    'GET',
                    url,
                    headers=self.headers,
                    params=params
                )
                
                if response and 'transaction_details' in response:
                    transactions = response['transaction_details']
                    all_transactions.extend(transactions)
                    logger.info(f"Retrieved {len(transactions)} transactions")
                    
                    # Check for next page
                    if 'next_page_token' in response and response['next_page_token']:
                        next_page_token = response['next_page_token']
                    else:
                        break
                else:
                    logger.error(f"Failed to get transactions: {response}")
                    break
            
            logger.info(f"Total transactions retrieved: {len(all_transactions)}")
            return all_transactions
                
        except Exception as e:
            logger.error(f"Error getting transactions: {e}")
            return []
    
    def get_payments(self, days_back: int = 30, page_size: int = 100) -> List[Dict]:
        """
        Get PayPal payments
        """
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            date_range = format_date_range(days_back)
            url = f"{self.base_url}/v1/payments/payment"
            params = {
                'start_date': date_range['start_datetime'],
                'end_date': date_range['end_datetime'],
                'count': page_size
            }
            
            all_payments = []
            next_id = None
            
            while True:
                if next_id:
                    params['start_id'] = next_id
                
                response = self.api_helper.make_request(
                    'GET',
                    url,
                    headers=self.headers,
                    params=params
                )
                
                if response and 'payments' in response:
                    payments = response['payments']
                    all_payments.extend(payments)
                    logger.info(f"Retrieved {len(payments)} payments")
                    
                    # Check for next page
                    if 'next_id' in response and response['next_id']:
                        next_id = response['next_id']
                    else:
                        break
                else:
                    logger.error(f"Failed to get payments: {response}")
                    break
            
            logger.info(f"Total payments retrieved: {len(all_payments)}")
            return all_payments
                
        except Exception as e:
            logger.error(f"Error getting payments: {e}")
            return []
    
    def get_orders(self, days_back: int = 30, page_size: int = 100) -> List[Dict]:
        """
        Get PayPal orders
        """
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            date_range = format_date_range(days_back)
            url = f"{self.base_url}/v2/checkout/orders"
            params = {
                'start_time': date_range['start_datetime'],
                'end_time': date_range['end_datetime'],
                'page_size': page_size
            }
            
            all_orders = []
            next_page_token = None
            
            while True:
                if next_page_token:
                    params['page_token'] = next_page_token
                
                response = self.api_helper.make_request(
                    'GET',
                    url,
                    headers=self.headers,
                    params=params
                )
                
                if response and 'orders' in response:
                    orders = response['orders']
                    all_orders.extend(orders)
                    logger.info(f"Retrieved {len(orders)} orders")
                    
                    # Check for next page
                    if 'next_page_token' in response and response['next_page_token']:
                        next_page_token = response['next_page_token']
                    else:
                        break
                else:
                    logger.error(f"Failed to get orders: {response}")
                    break
            
            logger.info(f"Total orders retrieved: {len(all_orders)}")
            return all_orders
                
        except Exception as e:
            logger.error(f"Error getting orders: {e}")
            return []
    
    def get_webhooks(self) -> List[Dict]:
        """
        Get PayPal webhooks
        """
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            url = f"{self.base_url}/v1/notifications/webhooks"
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=self.headers
            )
            
            if response and 'webhooks' in response:
                webhooks = response['webhooks']
                logger.info(f"Retrieved {len(webhooks)} webhooks")
                return webhooks
            else:
                logger.error(f"Failed to get webhooks: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting webhooks: {e}")
            return []
    
    def get_balance(self) -> List[Dict]:
        """
        Get PayPal account balance
        """
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            url = f"{self.base_url}/v1/accounts/balance"
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=self.headers
            )
            
            if response and 'balances' in response:
                balances = response['balances']
                logger.info(f"Retrieved balance information")
                return balances
            else:
                logger.error(f"Failed to get balance: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting balance: {e}")
            return []
    
    def get_payouts(self, days_back: int = 30) -> List[Dict]:
        """
        Get PayPal payouts
        """
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            date_range = format_date_range(days_back)
            url = f"{self.base_url}/v1/payments/payouts"
            params = {
                'start_date': date_range['start_datetime'],
                'end_date': date_range['end_datetime']
            }
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=self.headers,
                params=params
            )
            
            if response and 'payouts' in response:
                payouts = response['payouts']
                logger.info(f"Retrieved {len(payouts)} payouts")
                return payouts
            else:
                logger.error(f"Failed to get payouts: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting payouts: {e}")
            return []

def main():
    """
    Main function to run PayPal data extraction
    """
    # Use sandbox=False for production, True for testing
    client = PayPalClient(sandbox=False)
    
    # Authenticate
    if not client.authenticate():
        logger.error("Failed to authenticate with PayPal")
        return
    
    # Get transactions
    logger.info("Fetching transactions...")
    transactions = client.get_transactions()
    if transactions:
        save_to_csv(transactions, "paypal_transactions")
        save_to_json(transactions, "paypal_transactions")
    
    # Get payments
    logger.info("Fetching payments...")
    payments = client.get_payments()
    if payments:
        save_to_csv(payments, "paypal_payments")
        save_to_json(payments, "paypal_payments")
    
    # Get orders
    logger.info("Fetching orders...")
    orders = client.get_orders()
    if orders:
        save_to_csv(orders, "paypal_orders")
        save_to_json(orders, "paypal_orders")
    
    # Get balance
    logger.info("Fetching balance...")
    balance = client.get_balance()
    if balance:
        save_to_csv(balance, "paypal_balance")
        save_to_json(balance, "paypal_balance")
    
    # Get payouts
    logger.info("Fetching payouts...")
    payouts = client.get_payouts()
    if payouts:
        save_to_csv(payouts, "paypal_payouts")
        save_to_json(payouts, "paypal_payouts")
    
    # Get webhooks
    logger.info("Fetching webhooks...")
    webhooks = client.get_webhooks()
    if webhooks:
        save_to_csv(webhooks, "paypal_webhooks")
        save_to_json(webhooks, "paypal_webhooks")
    
    logger.info("PayPal data extraction completed")

if __name__ == "__main__":
    main() 