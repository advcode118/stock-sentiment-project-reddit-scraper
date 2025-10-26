#!/usr/bin/env python3
"""
Batch analyze multiple texts and export results to CSV
"""

from batch_analyzer import BatchStockAnalyzer
import json

def main():
    """Batch analyze multiple texts."""
    
    # Initialize batch analyzer
    batch_analyzer = BatchStockAnalyzer()
    
    # Your texts to analyze - each text needs an 'id' and 'text' field
    texts_to_analyze = [
        {
            'id': 'news_1',
            'text': 'Apple (AAPL) just announced amazing Q4 earnings that beat expectations by 15%. The new iPhone sales are through the roof!'
        },
        {
            'id': 'social_1', 
            'text': '$TSLA to the moon! 🚀 Tesla just crushed delivery expectations and the stock is undervalued.'
        },
        {
            'id': 'analysis_1',
            'text': 'Microsoft (MSFT) continues to show strong growth in their cloud business. Azure revenue increased 35% year-over-year.'
        },
        # ADD MORE TEXTS HERE:
        # {
        #     'id': 'your_id',
        #     'text': 'Your text about stocks here...'
        # },
    ]
    
    print("=== Batch Analyzing Your Texts ===\n")
    
    # Analyze all texts
    results = batch_analyzer.analyze_texts(texts_to_analyze)
    
    # Export to CSV
    csv_file = batch_analyzer.export_to_csv('my_analysis_results.csv')
    print(f"Results exported to: {csv_file}")
    
    # Export to JSON
    json_file = batch_analyzer.export_to_json('my_analysis_results.json')
    print(f"Results exported to: {json_file}")
    
    # Show summary
    summary = batch_analyzer.get_summary()
    print(f"\nSummary:")
    print(f"Total texts analyzed: {summary['total_texts_analyzed']}")
    print(f"Texts with signals: {summary['texts_with_signals']}")
    print(f"Total signals generated: {summary['total_signals_generated']}")
    print(f"Signal rate: {summary['signal_rate']:.2%}")

if __name__ == "__main__":
    main()
