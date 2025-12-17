"""
Fairing API Client
Pulls NPS (Net Promoter Score) data from Fairing platform
"""

import json
import logging
import hmac
import hashlib
import time
from datetime import datetime, timedelta
from typing import Dict, List, Optional

from config import FAIRING_CONFIG
from utils import APIHelper, save_to_csv, save_to_json, format_date_range, validate_response

logger = logging.getLogger(__name__)

class FairingClient:
    """Client for Fairing API"""
    
    def __init__(self):
        self.config = FAIRING_CONFIG
        self.api_helper = APIHelper()
        self.headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
    
    def _create_signature(self, method: str, path: str, timestamp: str, body: str = '') -> str:
        """
        Create HMAC signature for Fairing API authentication
        """
        message = f"{method}\n{path}\n{timestamp}\n{body}"
        signature = hmac.new(
            self.config['api_secret'].encode('utf-8'),
            message.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        return signature
    
    def _get_auth_headers(self, method: str, path: str, body: str = '') -> Dict[str, str]:
        """
        Get authenticated headers for API requests
        """
        timestamp = str(int(time.time()))
        signature = self._create_signature(method, path, timestamp, body)
        
        return {
            **self.headers,
            'X-Fairing-Api-Key': self.config['api_key'],
            'X-Fairing-Timestamp': timestamp,
            'X-Fairing-Signature': signature
        }
    
    def get_surveys(self) -> List[Dict]:
        """
        Get all surveys
        """
        try:
            url = f"{self.config['base_url']}/surveys"
            headers = self._get_auth_headers('GET', '/surveys')
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=headers
            )
            
            if response and 'data' in response:
                surveys = response['data']
                logger.info(f"Retrieved {len(surveys)} surveys")
                return surveys
            else:
                logger.error(f"Failed to get surveys: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting surveys: {e}")
            return []
    
    def get_survey_responses(self, survey_id: str, days_back: int = 30) -> List[Dict]:
        """
        Get responses for a specific survey
        """
        try:
            date_range = format_date_range(days_back)
            url = f"{self.config['base_url']}/surveys/{survey_id}/responses"
            params = {
                'start_date': date_range['start_date'],
                'end_date': date_range['end_date']
            }
            
            headers = self._get_auth_headers('GET', f'/surveys/{survey_id}/responses')
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=headers,
                params=params
            )
            
            if response and 'data' in response:
                responses = response['data']
                logger.info(f"Retrieved {len(responses)} responses for survey {survey_id}")
                return responses
            else:
                logger.error(f"Failed to get survey responses: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting survey responses: {e}")
            return []
    
    def get_nps_data(self, days_back: int = 30) -> List[Dict]:
        """
        Get NPS (Net Promoter Score) data
        """
        try:
            date_range = format_date_range(days_back)
            url = f"{self.config['base_url']}/nps"
            params = {
                'start_date': date_range['start_date'],
                'end_date': date_range['end_date']
            }
            
            headers = self._get_auth_headers('GET', '/nps')
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=headers,
                params=params
            )
            
            if response and 'data' in response:
                nps_data = response['data']
                logger.info(f"Retrieved NPS data")
                return nps_data
            else:
                logger.error(f"Failed to get NPS data: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting NPS data: {e}")
            return []
    
    def get_customer_feedback(self, days_back: int = 30) -> List[Dict]:
        """
        Get customer feedback data
        """
        try:
            date_range = format_date_range(days_back)
            url = f"{self.config['base_url']}/feedback"
            params = {
                'start_date': date_range['start_date'],
                'end_date': date_range['end_date']
            }
            
            headers = self._get_auth_headers('GET', '/feedback')
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=headers,
                params=params
            )
            
            if response and 'data' in response:
                feedback = response['data']
                logger.info(f"Retrieved {len(feedback)} feedback entries")
                return feedback
            else:
                logger.error(f"Failed to get customer feedback: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting customer feedback: {e}")
            return []
    
    def get_survey_metrics(self, survey_id: str, days_back: int = 30) -> List[Dict]:
        """
        Get metrics for a specific survey
        """
        try:
            date_range = format_date_range(days_back)
            url = f"{self.config['base_url']}/surveys/{survey_id}/metrics"
            params = {
                'start_date': date_range['start_date'],
                'end_date': date_range['end_date']
            }
            
            headers = self._get_auth_headers('GET', f'/surveys/{survey_id}/metrics')
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=headers,
                params=params
            )
            
            if response and 'data' in response:
                metrics = response['data']
                logger.info(f"Retrieved metrics for survey {survey_id}")
                return metrics
            else:
                logger.error(f"Failed to get survey metrics: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting survey metrics: {e}")
            return []
    
    def get_campaigns(self) -> List[Dict]:
        """
        Get all campaigns
        """
        try:
            url = f"{self.config['base_url']}/campaigns"
            headers = self._get_auth_headers('GET', '/campaigns')
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=headers
            )
            
            if response and 'data' in response:
                campaigns = response['data']
                logger.info(f"Retrieved {len(campaigns)} campaigns")
                return campaigns
            else:
                logger.error(f"Failed to get campaigns: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting campaigns: {e}")
            return []
    
    def get_campaign_responses(self, campaign_id: str, days_back: int = 30) -> List[Dict]:
        """
        Get responses for a specific campaign
        """
        try:
            date_range = format_date_range(days_back)
            url = f"{self.config['base_url']}/campaigns/{campaign_id}/responses"
            params = {
                'start_date': date_range['start_date'],
                'end_date': date_range['end_date']
            }
            
            headers = self._get_auth_headers('GET', f'/campaigns/{campaign_id}/responses')
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=headers,
                params=params
            )
            
            if response and 'data' in response:
                responses = response['data']
                logger.info(f"Retrieved {len(responses)} responses for campaign {campaign_id}")
                return responses
            else:
                logger.error(f"Failed to get campaign responses: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting campaign responses: {e}")
            return []
    
    def get_export_data(self, export_type: str = 'nps', days_back: int = 30) -> List[Dict]:
        """
        Get export data for various types
        """
        try:
            date_range = format_date_range(days_back)
            url = f"{self.config['base_url']}/exports/{export_type}"
            params = {
                'start_date': date_range['start_date'],
                'end_date': date_range['end_date']
            }
            
            headers = self._get_auth_headers('GET', f'/exports/{export_type}')
            
            response = self.api_helper.make_request(
                'GET',
                url,
                headers=headers,
                params=params
            )
            
            if response and 'data' in response:
                export_data = response['data']
                logger.info(f"Retrieved {export_type} export data")
                return export_data
            else:
                logger.error(f"Failed to get {export_type} export data: {response}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting {export_type} export data: {e}")
            return []

def main():
    """
    Main function to run Fairing data extraction
    """
    client = FairingClient()
    
    # Get surveys
    logger.info("Fetching surveys...")
    surveys = client.get_surveys()
    if surveys:
        save_to_csv(surveys, "fairing_surveys")
        save_to_json(surveys, "fairing_surveys")
    
    # Get NPS data
    logger.info("Fetching NPS data...")
    nps_data = client.get_nps_data()
    if nps_data:
        save_to_csv(nps_data, "fairing_nps_data")
        save_to_json(nps_data, "fairing_nps_data")
    
    # Get customer feedback
    logger.info("Fetching customer feedback...")
    feedback = client.get_customer_feedback()
    if feedback:
        save_to_csv(feedback, "fairing_customer_feedback")
        save_to_json(feedback, "fairing_customer_feedback")
    
    # Get campaigns
    logger.info("Fetching campaigns...")
    campaigns = client.get_campaigns()
    if campaigns:
        save_to_csv(campaigns, "fairing_campaigns")
        save_to_json(campaigns, "fairing_campaigns")
    
    # Get responses for each survey
    if surveys:
        logger.info("Fetching survey responses...")
        all_responses = []
        for survey in surveys[:5]:  # Limit to first 5 surveys to avoid rate limits
            survey_id = survey.get('id')
            if survey_id:
                responses = client.get_survey_responses(survey_id)
                all_responses.extend(responses)
        
        if all_responses:
            save_to_csv(all_responses, "fairing_survey_responses")
            save_to_json(all_responses, "fairing_survey_responses")
    
    # Get responses for each campaign
    if campaigns:
        logger.info("Fetching campaign responses...")
        all_campaign_responses = []
        for campaign in campaigns[:5]:  # Limit to first 5 campaigns to avoid rate limits
            campaign_id = campaign.get('id')
            if campaign_id:
                responses = client.get_campaign_responses(campaign_id)
                all_campaign_responses.extend(responses)
        
        if all_campaign_responses:
            save_to_csv(all_campaign_responses, "fairing_campaign_responses")
            save_to_json(all_campaign_responses, "fairing_campaign_responses")
    
    # Get export data
    logger.info("Fetching export data...")
    export_types = ['nps', 'feedback', 'surveys']
    for export_type in export_types:
        export_data = client.get_export_data(export_type)
        if export_data:
            save_to_csv(export_data, f"fairing_export_{export_type}")
            save_to_json(export_data, f"fairing_export_{export_type}")
    
    logger.info("Fairing data extraction completed")

if __name__ == "__main__":
    main() 