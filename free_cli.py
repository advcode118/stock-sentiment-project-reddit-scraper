#!/usr/bin/env python3
"""
Free CLI for Stock Sentiment Analyzer
Uses free APIs: Hugging Face (completely free) and demo mode
"""

import argparse
import sys
import os
from datetime import datetime
from multi_api_analyzer import MultiAPIStockSentimentAnalyzer

def analyze_single_text(text: str, api_provider: str = "huggingface", output_format: str = 'text'):
    """Analyze a single text and return results."""
    try:
        analyzer = MultiAPIStockSentimentAnalyzer(api_provider=api_provider)
        signals = analyzer.analyze_text(text)
        
        if output_format == 'json':
            import json
            result = {
                'timestamp': datetime.now().isoformat(),
                'api_provider': api_provider,
                'text': text,
                'signals': []
            }
            for signal in signals:
                result['signals'].append({
                    'stock_symbol': signal.stock_symbol,
                    'timeframe_days': signal.timeframe_days,
                    'buy_percentage': signal.buy_percentage,
                    'sell_percentage': signal.sell_percentage,
                    'confidence': signal.confidence,
                    'source_text': signal.source_text,
                    'analysis_date': signal.analysis_date.isoformat(),
                    'is_valid': signal.is_valid
                })
            return json.dumps(result, indent=2)
        else:
            return analyzer.format_signals(signals)
            
    except Exception as e:
        return f"Error analyzing text: {e}"

def analyze_file(file_path: str, api_provider: str = "huggingface", output_format: str = 'text'):
    """Analyze text from a file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
        return analyze_single_text(text, api_provider, output_format)
    except Exception as e:
        return f"Error reading file: {e}"

def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(
        description='Free Stock Sentiment Analyzer - Analyze text for trading signals using free APIs',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Analyze text with Hugging Face API (free)
  python free_cli.py --text "Apple (AAPL) is doing great! Buy now!" --api huggingface
  
  # Analyze text in demo mode (no API key needed)
  python free_cli.py --text "Tesla (TSLA) earnings beat expectations" --api demo
  
  # Analyze text from file
  python free_cli.py --file news_article.txt --api huggingface
  
  # Output as JSON
  python free_cli.py --text "..." --api huggingface --format json

Free API Options:
  - huggingface: Uses Hugging Face Inference API (completely free, requires free account)
  - demo: Uses keyword-based analysis (no API key needed, for testing)
        """
    )
    
    # Main arguments
    parser.add_argument('--text', '-t', help='Text to analyze')
    parser.add_argument('--file', '-f', help='File containing text to analyze')
    parser.add_argument('--api', choices=['huggingface', 'demo'], default='demo',
                       help='API provider to use (default: demo)')
    parser.add_argument('--format', choices=['text', 'json'], default='text',
                       help='Output format (default: text)')
    
    args = parser.parse_args()
    
    # Process based on arguments
    if args.text:
        result = analyze_single_text(args.text, args.api, args.format)
        print(result)
    elif args.file:
        result = analyze_file(args.file, args.api, args.format)
        print(result)
    else:
        parser.print_help()
        print("\n" + "="*60)
        print("QUICK START:")
        print("python free_cli.py --text 'Apple (AAPL) is doing great!' --api demo")
        print("="*60)

if __name__ == "__main__":
    main()
