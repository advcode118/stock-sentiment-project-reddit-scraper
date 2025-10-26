#!/usr/bin/env python3
"""
Command Line Interface for Stock Sentiment Analyzer
"""

import argparse
import sys
import os
from datetime import datetime
from stock_sentiment_analyzer import StockSentimentAnalyzer
from batch_analyzer import BatchStockAnalyzer

def analyze_single_text(text: str, max_age_days: int = 30, output_format: str = 'text'):
    """Analyze a single text and return results."""
    try:
        analyzer = StockSentimentAnalyzer()
        signals = analyzer.analyze_text(text, max_age_days)
        
        if output_format == 'json':
            import json
            result = {
                'timestamp': datetime.now().isoformat(),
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

def analyze_file(file_path: str, max_age_days: int = 30, output_format: str = 'text'):
    """Analyze text from a file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
        return analyze_single_text(text, max_age_days, output_format)
    except Exception as e:
        return f"Error reading file: {e}"

def analyze_batch(input_file: str, output_file: str = None, max_age_days: int = 30):
    """Analyze multiple texts from a JSON file."""
    try:
        import json
        
        # Read input file
        with open(input_file, 'r', encoding='utf-8') as f:
            texts = json.load(f)
        
        # Ensure texts is a list of dictionaries with 'id' and 'text' keys
        if not isinstance(texts, list):
            return "Input file must contain a JSON array of text objects"
        
        for i, text_obj in enumerate(texts):
            if not isinstance(text_obj, dict) or 'text' not in text_obj:
                texts[i] = {'id': f'text_{i+1}', 'text': str(text_obj)}
            elif 'id' not in text_obj:
                text_obj['id'] = f'text_{i+1}'
        
        # Analyze texts
        batch_analyzer = BatchStockAnalyzer()
        results = batch_analyzer.analyze_texts(texts, max_age_days)
        
        # Export results
        if output_file:
            if output_file.endswith('.csv'):
                filename = batch_analyzer.export_to_csv(output_file)
            elif output_file.endswith('.json'):
                filename = batch_analyzer.export_to_json(output_file)
            else:
                filename = batch_analyzer.export_to_csv(output_file + '.csv')
        else:
            filename = batch_analyzer.export_to_csv()
        
        # Show summary
        summary = batch_analyzer.get_summary()
        result = f"Batch analysis completed!\n"
        result += f"Total texts analyzed: {summary['total_texts_analyzed']}\n"
        result += f"Texts with signals: {summary['texts_with_signals']}\n"
        result += f"Total signals generated: {summary['total_signals_generated']}\n"
        result += f"Signal rate: {summary['signal_rate']:.2%}\n"
        result += f"Results exported to: {filename}\n"
        
        return result
        
    except Exception as e:
        return f"Error in batch analysis: {e}"

def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(
        description='Stock Sentiment Analyzer - Analyze text for trading signals',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Analyze text directly
  python cli.py --text "Apple (AAPL) is doing great! Buy now!"
  
  # Analyze text from file
  python cli.py --file news_article.txt
  
  # Analyze with custom age limit
  python cli.py --text "..." --max-age 60
  
  # Output as JSON
  python cli.py --text "..." --format json
  
  # Batch process from JSON file
  python cli.py --batch input.json --output results.csv
        """
    )
    
    # Main arguments
    parser.add_argument('--text', '-t', help='Text to analyze')
    parser.add_argument('--file', '-f', help='File containing text to analyze')
    parser.add_argument('--batch', '-b', help='JSON file with multiple texts for batch processing')
    parser.add_argument('--output', '-o', help='Output file for batch processing')
    
    # Options
    parser.add_argument('--max-age', type=int, default=30, 
                       help='Maximum age of text in days (default: 30)')
    parser.add_argument('--format', choices=['text', 'json'], default='text',
                       help='Output format (default: text)')
    parser.add_argument('--api-key', help='OpenAI API key (overrides environment variable)')
    
    args = parser.parse_args()
    
    # Set API key if provided
    if args.api_key:
        os.environ['OPENAI_API_KEY'] = args.api_key
    
    # Check if API key is set
    if not os.getenv('OPENAI_API_KEY'):
        print("Error: OPENAI_API_KEY environment variable is required.")
        print("Set it with: export OPENAI_API_KEY=your_key_here")
        print("Or use: python cli.py --api-key your_key_here --text '...'")
        sys.exit(1)
    
    # Process based on arguments
    if args.batch:
        result = analyze_batch(args.batch, args.output, args.max_age)
        print(result)
    elif args.text:
        result = analyze_single_text(args.text, args.max_age, args.format)
        print(result)
    elif args.file:
        result = analyze_file(args.file, args.max_age, args.format)
        print(result)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()

