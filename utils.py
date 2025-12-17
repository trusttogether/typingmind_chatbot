"""
Utility functions for API interactions
"""

import requests
import json
import time
import logging
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List
import pandas as pd

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class APIHelper:
    """Helper class for API interactions with retry logic and error handling"""
    
    def __init__(self, timeout: int = 30, max_retries: int = 3, retry_delay: int = 1):
        self.timeout = timeout
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.session = requests.Session()
    
    def make_request(self, method: str, url: str, headers: Dict = None, 
                    data: Dict = None, json_data: Dict = None, 
                    params: Dict = None) -> Optional[Dict]:
        """
        Make HTTP request with retry logic
        """
        for attempt in range(self.max_retries):
            try:
                response = self.session.request(
                    method=method,
                    url=url,
                    headers=headers,
                    data=data,
                    json=json_data,
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                return response.json()
            except requests.exceptions.RequestException as e:
                logger.warning(f"Attempt {attempt + 1} failed: {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay * (attempt + 1))
                else:
                    logger.error(f"All {self.max_retries} attempts failed for {url}")
                    return None
    
    def get_access_token(self, auth_url: str, credentials: Dict) -> Optional[str]:
        """
        Generic method to get access token
        """
        try:
            response = self.make_request('POST', auth_url, json_data=credentials)
            if response and 'token' in response:
                return response['token']
            elif response and 'access_token' in response:
                return response['access_token']
            else:
                logger.error(f"Unexpected auth response format: {response}")
                return None
        except Exception as e:
            logger.error(f"Error getting access token: {e}")
            return None

def save_to_csv(data: List[Dict], filename: str, output_dir: str = "output"):
    """
    Save data to CSV file
    """
    import os
    os.makedirs(output_dir, exist_ok=True)
    
    if data:
        df = pd.DataFrame(data)
        filepath = os.path.join(output_dir, f"{filename}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")
        df.to_csv(filepath, index=False)
        logger.info(f"Data saved to {filepath}")
        return filepath
    else:
        logger.warning("No data to save")
        return None

def save_to_json(data: List[Dict], filename: str, output_dir: str = "output"):
    """
    Save data to JSON file
    """
    import os
    os.makedirs(output_dir, exist_ok=True)
    
    if data:
        filepath = os.path.join(output_dir, f"{filename}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2, default=str)
        logger.info(f"Data saved to {filepath}")
        return filepath
    else:
        logger.warning("No data to save")
        return None

def format_date_range(days_back: int = 30) -> Dict[str, str]:
    """
    Generate date range for API queries
    """
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days_back)
    
    return {
        'start_date': start_date.strftime('%Y-%m-%d'),
        'end_date': end_date.strftime('%Y-%m-%d'),
        'start_datetime': start_date.isoformat(),
        'end_datetime': end_date.isoformat()
    }

def validate_response(response: Dict, required_fields: List[str] = None) -> bool:
    """
    Validate API response structure
    """
    if not response:
        return False
    
    if required_fields:
        for field in required_fields:
            if field not in response:
                logger.error(f"Missing required field: {field}")
                return False
    
    return True 