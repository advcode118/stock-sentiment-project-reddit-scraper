#!/usr/bin/env python3
"""
Demo script that shows basic functionality without requiring an API key
"""

from stock_sentiment_analyzer import StockSentimentAnalyzer
import os

def demo_basic_functionality():
    """Demonstrate basic functionality without API calls."""
    print("=== Stock Sentiment Analyzer Demo (No API Required) ===\n")
    
    # Create analyzer instance without API key for basic functionality
    try:
        # This will fail if no API key, but we can still test basic features
        analyzer = StockSentimentAnalyzer()
    except ValueError:
        print("No API key found - demonstrating basic functionality only\n")
        
        # Create a mock analyzer for demonstration
        class MockAnalyzer:
            def __init__(self):
                self.stock_symbols = {'AAPL', 'MSFT', 'GOOGL', 'TSLA', 'META', 'NVDA'}
            
            def extract_stock_symbols(self, text):
                import re
                pattern = r'\b[A-Z]{1,5}\b'
                potential_symbols = re.findall(pattern, text.upper())
                return [symbol for symbol in potential_symbols if symbol in self.stock_symbols]
            
            def extract_date(self, text):
                import re
                from datetime import datetime
                date_patterns = [
                    r'(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
                    r'(\d{4}[/-]\d{1,2}[/-]\d{1,2})',
                ]
                
                for pattern in date_patterns:
                    match = re.search(pattern, text)
                    if match:
                        try:
                            date_str = match.group(1)
                            for fmt in ['%m/%d/%Y', '%m-%d-%Y', '%Y/%m/%d', '%Y-%m-%d']:
                                try:
                                    return datetime.strptime(date_str, fmt)
                                except ValueError:
                                    continue
                        except:
                            continue
                return None
            
            def is_recent_text(self, text, max_days=30):
                from datetime import datetime
                extracted_date = self.extract_date(text)
                if not extracted_date:
                    return True
                days_ago = (datetime.now() - extracted_date).days
                return days_ago <= max_days
        
        analyzer = MockAnalyzer()
    
    # Test texts
    test_texts = [
        "Apple (AAPL) just announced amazing Q4 earnings that beat expectations by 15%!",
        "Microsoft (MSFT) continues to show strong growth in their cloud business.",
        "Tesla (TSLA) reported disappointing delivery numbers for Q3 2024.",
        "This is just general market commentary without any specific stock mentions.",
        "The earnings report from 01/15/2023 shows strong performance.",
        "Recent news from 10/24/2024 indicates positive trends."
    ]
    
    print("Testing stock symbol extraction:")
    print("-" * 40)
    
    for i, text in enumerate(test_texts, 1):
        print(f"\nTest {i}: {text}")
        
        # Extract stock symbols
        symbols = analyzer.extract_stock_symbols(text)
        print(f"  Found symbols: {symbols}")
        
        # Extract date
        date = analyzer.extract_date(text)
        print(f"  Found date: {date}")
        
        # Check if recent
        is_recent = analyzer.is_recent_text(text)
        print(f"  Is recent (within 30 days): {is_recent}")
    
    print("\n" + "=" * 60)
    print("DEMO COMPLETE!")
    print("\nTo use the full sentiment analysis features:")
    print("1. Get an OpenAI API key from https://platform.openai.com/api-keys")
    print("2. Edit the .env file and add your API key:")
    print("   OPENAI_API_KEY=your_actual_api_key_here")
    print("3. Run: python example_usage.py")

if __name__ == "__main__":
    demo_basic_functionality()

