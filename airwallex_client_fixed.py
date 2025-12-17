#!/usr/bin/env python3
"""
Airwallex API Client - FIXED VERSION
Pulls data from Airwallex virtual credit card platform
Uses correct authentication method from official API docs
"""

import json
import logging
import requests
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import base64

from config import AIRWALLEX_CONFIG

logger = logging.getLogger(__name__)

class AirwallexClientFixed:
    """Client for Airwallex API with correct authentication"""
    
    def __init__(self):
        self.config = AIRWALLEX_CONFIG
        self.access_token = None
        self.headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
    
    def authenticate(self) -> bool:
        """
        Authenticate with Airwallex API using correct method
        Based on: https://www.airwallex.com/docs/api
        """
        try:
            print("🔄 Authenticating with Airwallex API...")
            
            # Method 1: Try with API Key in Authorization header (most common)
            auth_headers = {
                'Content-Type': 'application/json',
                'Accept': 'application/json',
                'Authorization': f'Bearer {self.config["api_key"]}'
            }
            
            # Test authentication with a simple endpoint
            test_url = f"{self.config['base_url']}/accounts"
            
            print(f"Testing authentication with: {test_url}")
            print(f"Using API Key: {self.config['api_key'][:20]}...")
            
            response = requests.get(
                test_url,
                headers=auth_headers,
                timeout=30
            )
            
            if response.status_code == 200:
                print("✅ Authentication successful with API Key method!")
                self.access_token = self.config['api_key']
                self.headers['Authorization'] = f'Bearer {self.access_token}'
                return True
            
            # Method 2: Try with Client ID and API Key in body (legacy method)
            elif response.status_code == 401 or response.status_code == 403:
                print("🔄 Trying alternative authentication method...")
                
                auth_payload = {
                    "client_id": self.config['client_id'],
                    "client_secret": self.config['api_key'],
                    "grant_type": "client_credentials"
                }
                
                auth_headers = {
                    'Content-Type': 'application/json',
                    'Accept': 'application/json'
                }
                
                auth_response = requests.post(
                    self.config['auth_url'],
                    headers=auth_headers,
                    json=auth_payload,
                    timeout=30
                )
                
                if auth_response.status_code == 200:
                    token_data = auth_response.json()
                    if 'token' in token_data:
                        print("✅ Authentication successful with OAuth method!")
                        self.access_token = token_data['token']
                        self.headers['Authorization'] = f'Bearer {self.access_token}'
                        return True
                    else:
                        print(f"❌ No token in response: {token_data}")
                        return False
                else:
                    print(f"❌ OAuth authentication failed: {auth_response.status_code}")
                    print(f"Response: {auth_response.text}")
                    return False
            
            else:
                print(f"❌ Unexpected response: {response.status_code}")
                print(f"Response: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Authentication error: {e}")
            return False
    
    def get_accounts(self) -> List[Dict]:
        """Get Airwallex accounts"""
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            url = f"{self.config['base_url']}/accounts"
            
            print(f"📊 Fetching accounts from: {url}")
            
            response = requests.get(
                url,
                headers=self.headers,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                if 'data' in data:
                    accounts = data['data']
                    print(f"✅ Retrieved {len(accounts)} accounts")
                    return accounts
                else:
                    print(f"⚠️ No 'data' field in response: {data}")
                    return []
            else:
                print(f"❌ Failed to get accounts: {response.status_code}")
                print(f"Response: {response.text}")
                return []
                
        except Exception as e:
            print(f"❌ Error getting accounts: {e}")
            return []
    
    def get_virtual_cards(self, limit: int = 100) -> List[Dict]:
        """Get virtual credit cards"""
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            url = f"{self.config['base_url']}/virtual-cards"
            params = {'limit': limit}
            
            print(f"💳 Fetching virtual cards from: {url}")
            
            response = requests.get(
                url,
                headers=self.headers,
                params=params,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                if 'data' in data:
                    cards = data['data']
                    print(f"✅ Retrieved {len(cards)} virtual cards")
                    return cards
                else:
                    print(f"⚠️ No 'data' field in response: {data}")
                    return []
            else:
                print(f"❌ Failed to get virtual cards: {response.status_code}")
                print(f"Response: {response.text}")
                return []
                
        except Exception as e:
            print(f"❌ Error getting virtual cards: {e}")
            return []
    
    def get_card_transactions(self, card_id: str, days_back: int = 30) -> List[Dict]:
        """Get transactions for a specific virtual card"""
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            # Calculate date range
            end_date = datetime.now()
            start_date = end_date - timedelta(days=days_back)
            
            url = f"{self.config['base_url']}/virtual-cards/{card_id}/transactions"
            params = {
                'from': start_date.isoformat() + 'Z',
                'to': end_date.isoformat() + 'Z'
            }
            
            print(f"💰 Fetching transactions for card {card_id}")
            
            response = requests.get(
                url,
                headers=self.headers,
                params=params,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                if 'data' in data:
                    transactions = data['data']
                    print(f"✅ Retrieved {len(transactions)} transactions")
                    return transactions
                else:
                    print(f"⚠️ No 'data' field in response: {data}")
                    return []
            else:
                print(f"❌ Failed to get transactions: {response.status_code}")
                print(f"Response: {response.text}")
                return []
                
        except Exception as e:
            print(f"❌ Error getting card transactions: {e}")
            return []
    
    def get_balances(self, account_id: str) -> List[Dict]:
        """Get account balances"""
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            url = f"{self.config['base_url']}/accounts/{account_id}/balances"
            
            print(f"💵 Fetching balances for account {account_id}")
            
            response = requests.get(
                url,
                headers=self.headers,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                if 'data' in data:
                    balances = data['data']
                    print(f"✅ Retrieved {len(balances)} balance records")
                    return balances
                else:
                    print(f"⚠️ No 'data' field in response: {data}")
                    return []
            else:
                print(f"❌ Failed to get balances: {response.status_code}")
                print(f"Response: {response.text}")
                return []
                
        except Exception as e:
            print(f"❌ Error getting balances: {e}")
            return []
    
    def get_payments(self, days_back: int = 30) -> List[Dict]:
        """Get payment transactions"""
        if not self.access_token:
            if not self.authenticate():
                return []
        
        try:
            # Calculate date range
            end_date = datetime.now()
            start_date = end_date - timedelta(days=days_back)
            
            url = f"{self.config['base_url']}/payments"
            params = {
                'from': start_date.isoformat() + 'Z',
                'to': end_date.isoformat() + 'Z'
            }
            
            print(f"💸 Fetching payments from: {url}")
            
            response = requests.get(
                url,
                headers=self.headers,
                params=params,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                if 'data' in data:
                    payments = data['data']
                    print(f"✅ Retrieved {len(payments)} payments")
                    return payments
                else:
                    print(f"⚠️ No 'data' field in response: {data}")
                    return []
            else:
                print(f"❌ Failed to get payments: {response.status_code}")
                print(f"Response: {response.text}")
                return []
                
        except Exception as e:
            print(f"❌ Error getting payments: {e}")
            return []

def main():
    """Test the fixed Airwallex client"""
    print("="*60)
    print("AIRWALLEX API CLIENT - FIXED VERSION")
    print("="*60)
    
    client = AirwallexClientFixed()
    
    # Test authentication
    if client.authenticate():
        print("\n✅ Authentication successful! Testing endpoints...")
        
        # Test accounts
        accounts = client.get_accounts()
        if accounts:
            print(f"\n📊 Found {len(accounts)} accounts")
            # Save to file
            with open('airwallex_accounts.json', 'w') as f:
                json.dump(accounts, f, indent=2)
            print("💾 Accounts saved to airwallex_accounts.json")
        
        # Test virtual cards
        cards = client.get_virtual_cards()
        if cards:
            print(f"\n💳 Found {len(cards)} virtual cards")
            # Save to file
            with open('airwallex_cards.json', 'w') as f:
                json.dump(cards, f, indent=2)
            print("💾 Virtual cards saved to airwallex_cards.json")
        
        # Test payments
        payments = client.get_payments()
        if payments:
            print(f"\n💸 Found {len(payments)} payments")
            # Save to file
            with open('airwallex_payments.json', 'w') as f:
                json.dump(payments, f, indent=2)
            print("💾 Payments saved to airwallex_payments.json")
        
    else:
        print("\n❌ Authentication failed!")
        print("\n🔧 TROUBLESHOOTING:")
        print("1. Check your API key in config.py")
        print("2. Verify your Airwallex account is active")
        print("3. Check if IP whitelisting is required")
        print("4. Visit: https://www.airwallex.com/docs/api for latest docs")

if __name__ == "__main__":
    main() 