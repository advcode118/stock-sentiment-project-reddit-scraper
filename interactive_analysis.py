#!/usr/bin/env python3
"""
Interactive script to analyze texts you type in
"""

from stock_sentiment_analyzer import StockSentimentAnalyzer
import os

def main():
    """Interactive text analysis."""
    
    # Check if API key is set
    if not os.getenv('OPENAI_API_KEY'):
        print("Please set your OPENAI_API_KEY environment variable.")
        return
    
    # Initialize the analyzer
    analyzer = StockSentimentAnalyzer()
    
    print("=== Interactive Stock Sentiment Analysis ===")
    print("Type your texts about stocks and I'll analyze them!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    while True:
        # Get text from user
        print("Enter text to analyze (or 'quit' to exit):")
        user_text = input("> ").strip()
        
        # Check for exit commands
        if user_text.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if not user_text:
            print("Please enter some text to analyze.")
            continue
        
        print(f"\nAnalyzing: {user_text}\n")
        
        try:
            # Analyze the text
            signals = analyzer.analyze_text(user_text)
            
            # Display results
            print(analyzer.format_signals(signals))
            
        except Exception as e:
            print(f"Error analyzing text: {e}")
        
        print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
