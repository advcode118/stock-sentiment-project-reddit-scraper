#!/usr/bin/env python3
"""
Batch Stock Sentiment Analyzer

Process multiple texts and export results to CSV
"""

import csv
import json
from datetime import datetime
from typing import List, Dict
from stock_sentiment_analyzer import StockSentimentAnalyzer, TradingSignal

class BatchStockAnalyzer:
    """Batch processor for analyzing multiple texts."""
    
    def __init__(self, api_key: str = None):
        """Initialize the batch analyzer."""
        self.analyzer = StockSentimentAnalyzer(api_key)
        self.results = []
    
    def analyze_texts(self, texts: List[Dict[str, str]], max_age_days: int = 30) -> List[Dict]:
        """
        Analyze multiple texts.
        
        Args:
            texts: List of dictionaries with 'id' and 'text' keys
            max_age_days: Maximum age of text to analyze
        
        Returns:
            List of analysis results
        """
        results = []
        
        for i, text_data in enumerate(texts):
            print(f"Processing text {i+1}/{len(texts)}: {text_data.get('id', f'Text_{i+1}')}")
            
            text = text_data['text']
            text_id = text_data.get('id', f'Text_{i+1}')
            
            # Analyze the text
            signals = self.analyzer.analyze_text(text, max_age_days)
            
            # Store results
            result = {
                'text_id': text_id,
                'original_text': text,
                'signals': signals,
                'signal_count': len(signals),
                'analysis_date': datetime.now(),
                'has_signals': len(signals) > 0
            }
            
            results.append(result)
            self.results.append(result)
        
        return results
    
    def export_to_csv(self, filename: str = None) -> str:
        """Export results to CSV file."""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"trading_signals_{timestamp}.csv"
        
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = [
                'text_id', 'stock_symbol', 'timeframe_days', 'buy_percentage',
                'sell_percentage', 'confidence', 'analysis_date', 'source_text',
                'is_valid', 'original_text'
            ]
            
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            for result in self.results:
                if result['has_signals']:
                    for signal in result['signals']:
                        writer.writerow({
                            'text_id': result['text_id'],
                            'stock_symbol': signal.stock_symbol,
                            'timeframe_days': signal.timeframe_days,
                            'buy_percentage': signal.buy_percentage,
                            'sell_percentage': signal.sell_percentage,
                            'confidence': signal.confidence,
                            'analysis_date': signal.analysis_date.strftime('%Y-%m-%d %H:%M:%S'),
                            'source_text': signal.source_text,
                            'is_valid': signal.is_valid,
                            'original_text': result['original_text'][:500] + "..." if len(result['original_text']) > 500 else result['original_text']
                        })
                else:
                    # Write row for texts with no signals
                    writer.writerow({
                        'text_id': result['text_id'],
                        'stock_symbol': '',
                        'timeframe_days': '',
                        'buy_percentage': '',
                        'sell_percentage': '',
                        'confidence': '',
                        'analysis_date': result['analysis_date'].strftime('%Y-%m-%d %H:%M:%S'),
                        'source_text': '',
                        'is_valid': '',
                        'original_text': result['original_text'][:500] + "..." if len(result['original_text']) > 500 else result['original_text']
                    })
        
        return filename
    
    def export_to_json(self, filename: str = None) -> str:
        """Export results to JSON file."""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"trading_signals_{timestamp}.json"
        
        # Convert signals to serializable format
        serializable_results = []
        for result in self.results:
            serializable_result = {
                'text_id': result['text_id'],
                'original_text': result['original_text'],
                'signal_count': result['signal_count'],
                'analysis_date': result['analysis_date'].isoformat(),
                'has_signals': result['has_signals'],
                'signals': []
            }
            
            for signal in result['signals']:
                serializable_result['signals'].append({
                    'stock_symbol': signal.stock_symbol,
                    'timeframe_days': signal.timeframe_days,
                    'buy_percentage': signal.buy_percentage,
                    'sell_percentage': signal.sell_percentage,
                    'confidence': signal.confidence,
                    'source_text': signal.source_text,
                    'analysis_date': signal.analysis_date.isoformat(),
                    'is_valid': signal.is_valid
                })
            
            serializable_results.append(serializable_result)
        
        with open(filename, 'w', encoding='utf-8') as jsonfile:
            json.dump(serializable_results, jsonfile, indent=2, ensure_ascii=False)
        
        return filename
    
    def get_summary(self) -> Dict:
        """Get summary statistics of the analysis."""
        total_texts = len(self.results)
        texts_with_signals = sum(1 for r in self.results if r['has_signals'])
        total_signals = sum(r['signal_count'] for r in self.results)
        
        # Count signals by stock
        stock_counts = {}
        for result in self.results:
            for signal in result['signals']:
                stock = signal.stock_symbol
                stock_counts[stock] = stock_counts.get(stock, 0) + 1
        
        return {
            'total_texts_analyzed': total_texts,
            'texts_with_signals': texts_with_signals,
            'total_signals_generated': total_signals,
            'signal_rate': total_signals / total_texts if total_texts > 0 else 0,
            'top_stocks': sorted(stock_counts.items(), key=lambda x: x[1], reverse=True)[:10]
        }

def main():
    """Example usage of batch analyzer."""
    import os
    
    # Check if API key is set
    if not os.getenv('OPENAI_API_KEY'):
        print("Please set your OPENAI_API_KEY environment variable.")
        return
    
    # Sample texts for batch analysis
    sample_texts = [
        {
            'id': 'news_1',
            'text': 'Apple (AAPL) just announced amazing Q4 earnings that beat expectations by 15%. The new iPhone sales are through the roof and their services revenue is growing rapidly. I think this is a great buying opportunity for the next 3-6 months.'
        },
        {
            'id': 'news_2', 
            'text': 'Microsoft (MSFT) continues to show strong growth in their cloud business. Azure revenue increased 35% year-over-year. This is a solid long-term hold for the next 12-18 months.'
        },
        {
            'id': 'news_3',
            'text': 'Tesla (TSLA) reported disappointing delivery numbers for Q3. The company is facing increased competition and supply chain issues. I would avoid this stock for now.'
        },
        {
            'id': 'news_4',
            'text': 'This is just general market commentary without any specific stock mentions. The overall market sentiment seems mixed.'
        }
    ]
    
    print("=== Batch Stock Sentiment Analyzer ===\n")
    
    # Initialize batch analyzer
    batch_analyzer = BatchStockAnalyzer()
    
    # Analyze texts
    print("Analyzing texts...")
    results = batch_analyzer.analyze_texts(sample_texts)
    
    # Show summary
    summary = batch_analyzer.get_summary()
    print(f"\n=== Analysis Summary ===")
    print(f"Total texts analyzed: {summary['total_texts_analyzed']}")
    print(f"Texts with signals: {summary['texts_with_signals']}")
    print(f"Total signals generated: {summary['total_signals_generated']}")
    print(f"Signal rate: {summary['signal_rate']:.2%}")
    print(f"Top stocks: {summary['top_stocks']}")
    
    # Export results
    csv_file = batch_analyzer.export_to_csv()
    json_file = batch_analyzer.export_to_json()
    
    print(f"\nResults exported to:")
    print(f"- CSV: {csv_file}")
    print(f"- JSON: {json_file}")

if __name__ == "__main__":
    main()
