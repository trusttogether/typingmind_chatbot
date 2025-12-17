# Multi-Platform Data Extraction Scripts

This repository contains Python scripts to extract data from multiple platforms using their APIs. The scripts are designed to pull comprehensive data from Airwallex, PayPal, Fairing, and Richpanel platforms.

## Platforms Supported

1. **Airwallex** - Virtual Credit Cards and Financial Data
2. **PayPal** - Payment Processing and Transaction Data
3. **Fairing** - NPS (Net Promoter Score) and Customer Feedback Data
4. **Richpanel** - Customer Service and Support Data

## Features

- **Comprehensive Data Extraction**: Pulls multiple data types from each platform
- **Error Handling**: Robust error handling with retry logic
- **Rate Limiting**: Built-in rate limiting to avoid API restrictions
- **Multiple Output Formats**: Saves data in both CSV and JSON formats
- **Logging**: Detailed logging for debugging and monitoring
- **Modular Design**: Each platform has its own client class for easy maintenance

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd typingmind_chatbot
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify configuration**:
   - Check `config.py` to ensure all API credentials are correctly set
   - Update any missing or incorrect credentials

## Configuration

The API credentials are stored in `config.py`. Make sure all credentials are up to date:

```python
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
    'base_url': 'https://api-m.paypal.com',
    'sandbox_url': 'https://api-m.sandbox.paypal.com'
}

# Fairing Configuration
FAIRING_CONFIG = {
    'api_key': 'lknShGy72m25PvkiV1CZq-d2tR2IOpquygFlBGTGFEYKAiVi1N3sILx2I6Aa0IWz',
    'api_secret': 'CMH1f87swK7vv4TIIvWozBLxexFM0A70kmG-SofHtQWtRGzplWP8mEslIlO2s6zO',
    'base_url': 'https://api.fairing.co',
    'docs_url': 'https://docs.fairing.co/reference/api'
}

# Richpanel Configuration
RICHPANEL_CONFIG = {
    'api_key': 'FvThRvYnAa5t0mpP',
    'base_url': 'https://api.richpanel.com',
    'docs_url': 'https://developer.richpanel.com/docs/getting-started'
}
```

## Usage

### Run All Platforms

To extract data from all platforms at once:

```bash
python run_all_clients.py
```

This will:
- Run data extraction for all platforms
- Save results to the `output/` directory
- Generate a detailed log file
- Display a summary of results

### Run Individual Platforms

You can also run individual platform scripts:

```bash
# Airwallex
python airwallex_client.py

# PayPal
python paypal_client.py

# Fairing
python fairing_client.py

# Richpanel
python richpanel_client.py
```

## Data Extracted

### Airwallex
- Virtual credit cards
- Account information
- Payment data
- Transaction history
- Balance information

### PayPal
- Transaction history
- Payment data
- Order information
- Account balance
- Payout data
- Webhook configurations

### Fairing
- Survey data
- NPS (Net Promoter Score) data
- Customer feedback
- Campaign information
- Survey responses
- Campaign responses

### Richpanel
- Customer conversations
- Customer information
- Agent data
- Support tickets
- Conversation tags
- Team information
- Analytics data
- Conversation metrics

## Output Files

Data is saved in the `output/` directory with the following naming convention:
- `{platform}_{data_type}_{timestamp}.csv`
- `{platform}_{data_type}_{timestamp}.json`

Example files:
- `airwallex_virtual_cards_20241201_143022.csv`
- `paypal_transactions_20241201_143022.json`
- `fairing_nps_data_20241201_143022.csv`
- `richpanel_conversations_20241201_143022.json`

## Logging

Detailed logs are saved to:
- `data_extraction_{timestamp}.log` - Main execution log
- Console output for real-time monitoring

## Error Handling

The scripts include comprehensive error handling:
- **Authentication failures**: Logged with clear error messages
- **API rate limits**: Automatic retry with exponential backoff
- **Network errors**: Retry logic with configurable attempts
- **Data validation**: Checks for required fields in responses

## Rate Limiting

To avoid hitting API rate limits:
- Built-in delays between requests
- Limited concurrent requests
- Configurable retry delays
- Pagination handling for large datasets

## Customization

### Modify Date Ranges

To change the default date range (30 days), modify the `days_back` parameter:

```python
# In individual client scripts
transactions = client.get_transactions(days_back=60)  # Last 60 days
```

### Adjust Rate Limits

Modify the limits in the scripts to control data extraction:

```python
# Limit the number of items processed
for card in data['virtual_cards'][:10]:  # Process only first 10 cards
```

### Add New Data Types

To extract additional data types, add new methods to the client classes following the existing pattern.

## Troubleshooting

### Common Issues

1. **Authentication Errors**:
   - Verify API credentials in `config.py`
   - Check if credentials have expired
   - Ensure proper permissions for the API keys

2. **Rate Limit Errors**:
   - Increase delays between requests
   - Reduce the number of concurrent requests
   - Check API documentation for rate limits

3. **Network Errors**:
   - Check internet connectivity
   - Verify API endpoints are accessible
   - Review firewall settings

### Debug Mode

Enable debug logging by modifying the logging level:

```python
logging.basicConfig(level=logging.DEBUG)
```

## Security Notes

- API credentials are stored in plain text in `config.py`
- Consider using environment variables for production use
- Never commit API credentials to version control
- Rotate API keys regularly

## API Documentation Links

- **Airwallex**: https://www.airwallex.com/docs/api
- **PayPal**: https://developer.paypal.com/docs/api/
- **Fairing**: https://docs.fairing.co/reference/api
- **Richpanel**: https://developer.richpanel.com/docs/getting-started

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review the log files for error details
3. Consult the API documentation for each platform
4. Create an issue in the repository 