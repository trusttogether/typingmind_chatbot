#!/usr/bin/env python3
"""
Correct Richpanel API Client
Based on official documentation: https://developer.richpanel.com/docs/getting-started
"""

import json
import requests
import base64
import hashlib
import hmac
from datetime import datetime
from typing import Dict, List, Optional

from config import RICHPANEL_CONFIG

class CorrectRichpanelClient:
    """Correct Richpanel API Client based on official documentation"""
    
    def __init__(self):
        self.config = RICHPANEL_CONFIG
        self.base_url = "https://api.richpanel.com/v2"
        self.api_key = self.config['api_key']
        # Note: You need to add API_SECRET to your config.py
        self.api_secret = getattr(self.config, 'api_secret', None)
    
    def send_batch_events(self, events: List[Dict]) -> Dict:
        """
        Send batch events to Richpanel
        Based on: https://developer.richpanel.com/docs/getting-started
        """
        try:
            # Prepare events with required structure
            batch_data = {
                "event": "send_batch",
                "appClientId": self.api_key,
                "events": events
            }
            
            # Encode data as base64
            event_data = base64.b64encode(json.dumps(batch_data).encode()).decode()
            
            # Prepare request payload
            payload = {
                "hs": event_data
            }
            
            headers = {
                'Content-Type': 'application/json'
            }
            
            response = requests.post(
                f"{self.base_url}/bt",
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                print(f"✅ Successfully sent {len(events)} events to Richpanel")
                return response.json()
            else:
                print(f"❌ Failed to send events: HTTP {response.status_code}")
                print(f"Response: {response.text}")
                return None
                
        except Exception as e:
            print(f"❌ Error sending batch events: {e}")
            return None
    
    def send_order_event(self, order_data: Dict) -> Dict:
        """
        Send a single order event to Richpanel
        """
        event = {
            "event": "order",
            "properties": order_data,
            "appClientId": self.api_key
        }
        
        return self.send_batch_events([event])
    
    def send_identify_event(self, user_id: str, user_properties: Dict) -> Dict:
        """
        Send user identification event
        """
        event = {
            "event": "identify",
            "properties": {
                "uid": user_id,
                **user_properties
            },
            "appClientId": self.api_key
        }
        
        return self.send_batch_events([event])
    
    def test_connection(self) -> bool:
        """
        Test if we can connect to Richpanel API
        """
        try:
            # Try to send a minimal test event
            test_event = {
                "event": "test",
                "properties": {
                    "test": True,
                    "timestamp": datetime.now().isoformat()
                },
                "appClientId": self.api_key
            }
            
            result = self.send_batch_events([test_event])
            return result is not None
            
        except Exception as e:
            print(f"❌ Connection test failed: {e}")
            return False
    
    def get_api_info(self) -> Dict:
        """
        Get information about the API configuration
        """
        return {
            "base_url": self.base_url,
            "api_key": self.api_key[:10] + "..." if self.api_key else None,
            "api_secret_configured": self.api_secret is not None,
            "endpoint": f"{self.base_url}/bt",
            "documentation": "https://developer.richpanel.com/docs/getting-started"
        }

def test_richpanel_integration():
    """Test the correct Richpanel integration"""
    print("="*60)
    print("CORRECT RICHPANEL API TEST")
    print("="*60)
    
    client = CorrectRichpanelClient()
    
    # Show API info
    api_info = client.get_api_info()
    print("API Configuration:")
    for key, value in api_info.items():
        print(f"  {key}: {value}")
    print()
    
    # Test connection
    print("Testing connection...")
    if client.test_connection():
        print("✅ Connection successful!")
    else:
        print("❌ Connection failed")
        print("\n🔧 TO FIX:")
        print("1. Get API_KEY and API_SECRET from Richpanel Apps => Custom Connector")
        print("2. Update config.py with both API_KEY and API_SECRET")
        print("3. This API is for SENDING data TO Richpanel, not reading FROM Richpanel")
    
    return client

if __name__ == "__main__":
    test_richpanel_integration() 