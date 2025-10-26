#!/usr/bin/env python3
"""
Easy File Analyzer for Stock Sentiment
Just put your text in a file and run this script!
"""

import os
import sys
from multi_api_analyzer import MultiAPIStockSentimentAnalyzer

def analyze_text_file(filename, api_provider="huggingface"):
    """Analyze a text file and show results."""
    
    # Check if file exists
    if not os.path.exists(filename):
        print(f"❌ File '{filename}' not found!")
        return False
    
    try:
        # Read the file
        with open(filename, 'r', encoding='utf-8') as f:
            text = f.read().strip()
        
        if not text:
            print(f"❌ File '{filename}' is empty!")
            return False
        
        print(f"📄 Analyzing file: {filename}")
        print(f"🔍 Using API: {api_provider}")
        print(f"📝 Text length: {len(text)} characters")
        print("=" * 60)
        
        # Initialize analyzer
        analyzer = MultiAPIStockSentimentAnalyzer(api_provider=api_provider)
        
        # Analyze the text
        signals = analyzer.analyze_text(text)
        
        # Show results
        print(analyzer.format_signals(signals))
        
        # Show summary
        if signals:
            print(f"🎯 Found {len(signals)} trading signal(s)!")
            for signal in signals:
                print(f"   • {signal.stock_symbol}: {signal.buy_percentage}% buy, {signal.confidence:.2f} confidence")
        else:
            print("ℹ️  No trading signals found in this text.")
        
        return True
        
    except Exception as e:
        print(f"❌ Error analyzing file: {e}")
        return False

def main():
    """Main function with easy interface."""
    
    print("🚀 Stock Sentiment File Analyzer")
    print("=" * 40)
    
    # Get filename from user
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        filename = input("📁 Enter filename to analyze: ").strip()
    
    if not filename:
        print("❌ No filename provided!")
        return
    
    # Get API provider
    if len(sys.argv) > 2:
        api_provider = sys.argv[2]
    else:
        print("\n🔧 Choose API provider:")
        print("1. huggingface (free AI analysis)")
        print("2. demo (no API key needed)")
        choice = input("Enter choice (1 or 2): ").strip()
        
        if choice == "2":
            api_provider = "huggingface"  # This will use demo mode if no API key
        else:
            api_provider = "huggingface"
    
    print()
    
    # Analyze the file
    success = analyze_text_file(filename, api_provider)
    
    if success:
        print("\n✅ Analysis complete!")
    else:
        print("\n❌ Analysis failed!")

if __name__ == "__main__":
    main()
