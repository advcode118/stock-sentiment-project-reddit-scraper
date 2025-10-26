#!/usr/bin/env python3
"""
Test script to verify installation and basic functionality
"""

def test_imports():
    """Test if all required packages can be imported."""
    try:
        import openai
        print("✓ OpenAI package imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import OpenAI: {e}")
        return False
    
    try:
        import dotenv
        print("✓ python-dotenv package imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import python-dotenv: {e}")
        return False
    
    try:
        import pandas
        print("✓ Pandas package imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import pandas: {e}")
        return False
    
    try:
        import numpy
        print("✓ NumPy package imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import numpy: {e}")
        return False
    
    return True

def test_basic_functionality():
    """Test basic functionality without API calls."""
    try:
        from stock_sentiment_analyzer import StockSentimentAnalyzer, TradingSignal
        print("✓ Main classes imported successfully")
        
        # Test stock symbol extraction (without API key)
        analyzer = StockSentimentAnalyzer.__new__(StockSentimentAnalyzer)
        analyzer.stock_symbols = {'AAPL', 'MSFT', 'GOOGL'}
        
        test_text = "Apple (AAPL) is doing great!"
        symbols = analyzer.extract_stock_symbols(test_text)
        
        if 'AAPL' in symbols:
            print("✓ Stock symbol extraction working")
        else:
            print("✗ Stock symbol extraction failed")
            return False
        
        return True
        
    except Exception as e:
        print(f"✗ Basic functionality test failed: {e}")
        return False

if __name__ == "__main__":
    print("Testing Stock Sentiment Analyzer Installation...\n")
    
    print("1. Testing package imports:")
    imports_ok = test_imports()
    print()
    
    print("2. Testing basic functionality:")
    functionality_ok = test_basic_functionality()
    print()
    
    if imports_ok and functionality_ok:
        print("✓ All tests passed! The installation is working correctly.")
        print("\nNext steps:")
        print("1. Set your OPENAI_API_KEY environment variable")
        print("2. Run: python example_usage.py")
    else:
        print("✗ Some tests failed. Please check the installation.")
        print("Run: pip install -r requirements.txt")
