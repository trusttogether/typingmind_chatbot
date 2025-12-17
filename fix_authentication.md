# Fixing API Authentication Issues

## Current Status
✅ **FAIRING** - Working correctly  
✅ **RICHPANEL** - Working correctly  
❌ **AIRWALLEX** - Authentication failed (403 Forbidden)  
❌ **PAYPAL** - Authentication failed (401 Unauthorized)

## How to Fix Airwallex Authentication

### Step 1: Get Correct Credentials
1. Log into your [Airwallex Dashboard](https://www.airwallex.com/dashboard)
2. Go to **Settings** → **API Keys**
3. Create a new API key or copy existing one
4. Note down your **Client ID** and **API Key**

### Step 2: Update Config
Edit `config.py` and update the Airwallex section:

```python
AIRWALLEX_CONFIG = {
    'client_id': 'YOUR_ACTUAL_CLIENT_ID',
    'api_key': 'YOUR_ACTUAL_API_KEY',
    'base_url': 'https://api.airwallex.com/api/v1',
    'auth_url': 'https://api.airwallex.com/api/v1/authentication/login'
}
```

### Step 3: Test
```bash
python check_credentials.py
```

## How to Fix PayPal Authentication

### Step 1: Get Sandbox Credentials
1. Go to [PayPal Developer Dashboard](https://developer.paypal.com/)
2. Log in and go to **My Apps & Credentials**
3. Create a new app or use existing one
4. Copy **Client ID** and **Secret** from **Sandbox** tab

### Step 2: Update Config
Edit `config.py` and update the PayPal section:

```python
PAYPAL_CONFIG = {
    'client_id': 'YOUR_SANDBOX_CLIENT_ID',
    'client_secret': 'YOUR_SANDBOX_CLIENT_SECRET',
    'base_url': 'https://api-m.paypal.com',
    'sandbox_url': 'https://api-m.sandbox.paypal.com'
}
```

### Step 3: Test
```bash
python check_credentials.py
```

## Quick Test Commands

### Test Working APIs
```bash
python test_working_apis.py
```

### Test All APIs
```bash
python quick_api_test.py
```

### Check Credentials
```bash
python check_credentials.py
```

### Run Full Extraction
```bash
python run_all_clients.py
```

## What You Can Extract Now

### From Fairing (Working ✅)
- **Surveys** - All survey configurations
- **NPS Data** - Net Promoter Score responses
- **Customer Feedback** - Detailed feedback comments
- **Campaigns** - Marketing campaign data

### From Richpanel (Working ✅)
- **Conversations** - Customer support chats
- **Customers** - Customer profiles and data
- **Agents** - Support agent information
- **Tickets** - Support ticket details
- **Analytics** - Performance metrics

## Data Output
Working APIs will save data to:
- `fairing_data_YYYYMMDD_HHMMSS.json`
- `richpanel_data_YYYYMMDD_HHMMSS.json`

## Next Steps
1. Fix Airwallex and PayPal credentials
2. Run `python check_credentials.py` to verify
3. Run `python run_all_clients.py` for full extraction
4. Check generated JSON files for your data 