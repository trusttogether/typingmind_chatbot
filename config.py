"""
Configuration file for API credentials and endpoints
"""

# Airwallex Configuration
AIRWALLEX_CONFIG = {
    'client_id': '_tGMOJGMSi6R_FL0hSqOWg',
    
    'api_key': '4406cac9a22743126a6bb3c62584dd14a9a4491d1f7f19f55b71018bcbcf4fb3ad87d666b59d6de7ae778f38f695bffe',
    'base_url': 'https://api.airwallex.com/api/v1',
    'auth_url': 'https://api.airwallex.com/api/v1/authentication/login'
}

# PayPal Configuration
PAYPAL_CONFIG = {
    'client_id': 'AfGeEp8xXkeYFr56_tCllA0-P5gkCvp6yQb5xyfhiNyDdIsDwq_P0fQ4PIXV0ar0JOYFa0zYDQkT06ma',
    'client_secret': 'AfGeEp8xXkeYFr56_tCllA0-P5gkCvp6yQb5xyfhiNyDdIsDwq_P0fQ4PIXV0ar0JOYFa0zYDQkT06ma',
    'base_url': 'https://api-m.paypal.com',  # Production URL
    'sandbox_url': 'https://api-m.sandbox.paypal.com'  # Sandbox URL
}

# Fairing Configuration

FAIRING_CONFIG = {
    'api_key': 'lknShGy72m25PvkiV1CZq-d2tR2IOpquygFlBGTGFEYKAiVi1N3sILx2I6Aa0IWz',
    'api_secret': 'CMH1f87swK7vv4TIIvWozBLxexFM0A70kmG-SofHtQWtRGzplWP8mEslIlO2s6zO',
    'base_url': 'https://api.fairing.co',
    'docs_url': 'https://docs.fairing.co/reference/api'
}

# Richpanel Configuration (UPDATED based on official API reference)
RICHPANEL_CONFIG = {
    'api_key': 'FvThRvYnAa5t0mpP',  # Get from Richpanel Apps => Custom Connector
    'api_secret': 'YOUR_API_SECRET_HERE',  # Add your API_SECRET here
    'base_url': 'https://api.richpanel.com/v1',  # REST API v1 (for reading data)
    'batch_url': 'https://api.richpanel.com/v2',  # Batch API v2 (for sending data)
    'docs_url': 'https://developer.richpanel.com/reference/getting-started-with-your-api'
}

# Common settings
REQUEST_TIMEOUT = 30
MAX_RETRIES = 3
RETRY_DELAY = 1 