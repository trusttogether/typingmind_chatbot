"""
Test script to verify setup and configuration
"""

import sys
import importlib
import logging
from datetime import datetime

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    required_modules = [
        'requests',
        'pandas',
        'json',
        'logging',
        'datetime',
        'typing'
    ]
    
    failed_imports = []
    
    for module in required_modules:
        try:
            importlib.import_module(module)
            print(f"✅ {module}")
        except ImportError as e:
            print(f"❌ {module}: {e}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\nFailed to import: {', '.join(failed_imports)}")
        print("Please install missing dependencies: pip install -r requirements.txt")
        return False
    
    print("All imports successful!")
    return True

def test_config():
    """Test if configuration file can be loaded"""
    print("\nTesting configuration...")
    
    try:
        from config import (
            AIRWALLEX_CONFIG, 
            PAYPAL_CONFIG, 
            FAIRING_CONFIG, 
            RICHPANEL_CONFIG
        )
        
        # Check Airwallex config
        if AIRWALLEX_CONFIG.get('client_id') and AIRWALLEX_CONFIG.get('api_key'):
            print("✅ Airwallex configuration loaded")
        else:
            print("❌ Airwallex configuration incomplete")
        
        # Check PayPal config
        if PAYPAL_CONFIG.get('client_id') and PAYPAL_CONFIG.get('client_secret'):
            print("✅ PayPal configuration loaded")
        else:
            print("❌ PayPal configuration incomplete")
        
        # Check Fairing config
        if FAIRING_CONFIG.get('api_key') and FAIRING_CONFIG.get('api_secret'):
            print("✅ Fairing configuration loaded")
        else:
            print("❌ Fairing configuration incomplete")
        
        # Check Richpanel config
        if RICHPANEL_CONFIG.get('api_key'):
            print("✅ Richpanel configuration loaded")
        else:
            print("❌ Richpanel configuration incomplete")
        
        return True
        
    except ImportError as e:
        print(f"❌ Failed to import config: {e}")
        return False

def test_utils():
    """Test if utility functions can be imported"""
    print("\nTesting utilities...")
    
    try:
        from utils import APIHelper, save_to_csv, save_to_json, format_date_range
        print("✅ Utility functions imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Failed to import utilities: {e}")
        return False

def test_clients():
    """Test if client classes can be instantiated"""
    print("\nTesting client classes...")
    
    try:
        from airwallex_client import AirwallexClient
        from paypal_client import PayPalClient
        from fairing_client import FairingClient
        from richpanel_client import RichpanelClient
        
        # Test instantiation
        airwallex = AirwallexClient()
        paypal = PayPalClient()
        fairing = FairingClient()
        richpanel = RichpanelClient()
        
        print("✅ All client classes instantiated successfully")
        return True
        
    except Exception as e:
        print(f"❌ Failed to instantiate clients: {e}")
        return False

def test_date_utils():
    """Test date utility functions"""
    print("\nTesting date utilities...")
    
    try:
        from utils import format_date_range
        
        date_range = format_date_range(30)
        required_keys = ['start_date', 'end_date', 'start_datetime', 'end_datetime']
        
        for key in required_keys:
            if key not in date_range:
                print(f"❌ Missing key in date range: {key}")
                return False
        
        print("✅ Date utilities working correctly")
        return True
        
    except Exception as e:
        print(f"❌ Date utilities failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("SETUP VERIFICATION")
    print("=" * 50)
    print(f"Timestamp: {datetime.now()}")
    print(f"Python version: {sys.version}")
    print()
    
    tests = [
        ("Imports", test_imports),
        ("Configuration", test_config),
        ("Utilities", test_utils),
        ("Client Classes", test_clients),
        ("Date Utilities", test_date_utils)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:<20} {status}")
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Your setup is ready.")
        print("You can now run: python run_all_clients.py")
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above before proceeding.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 