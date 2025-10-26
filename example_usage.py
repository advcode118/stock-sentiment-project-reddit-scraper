#!/usr/bin/env python3
"""
Example usage of the Stock Sentiment Analyzer
"""

from stock_sentiment_analyzer import StockSentimentAnalyzer
import os

def main():
    """Demonstrate how to use the stock sentiment analyzer."""
    
    # Check if API key is set
    if not os.getenv('OPENAI_API_KEY'):
        print("Please set your OPENAI_API_KEY environment variable.")
        print("You can create a .env file with: OPENAI_API_KEY=your_key_here")
        return
    
    # Initialize the analyzer
    analyzer = StockSentimentAnalyzer()
    
    # Example texts for analysis
    test_texts = [
        """
        QBTS is not even a quantum computer. It's a sad "annealer" which doesn't even pretend to provide a quantum advantage. Their computers have been around forever and don't work. I have a lot more info on this, but it is a total mess.

QUBT is also not a quantum computing company.

RGTI is the most honest company in the space, I think because the CEO wants to avoid jail time. He will tell you he has no idea why his stock is up and there is no revenue for this.

IONQ is the most aggressive in saying they will be faster than NVDA, which I hope I have proved to you above is impossible.
        """,
        
        """
        Tesla (TSLA) reported disappointing delivery numbers for Q3. 
        The company is facing increased competition and supply chain issues. 
        I would avoid this stock for now and wait for better entry points.
        """,
        
        """
        Microsoft (MSFT) continues to show strong growth in their cloud business. 
        Azure revenue increased 35% year-over-year. This is a solid long-term hold 
        for the next 12-18 months. The stock is undervalued at current levels.
        """,
        
        """
        This is just a general market commentary without any specific stock mentions. 
        The overall market sentiment seems mixed with some sectors performing well 
        while others struggle with inflation concerns.
        """
    ]
    
    print("=== Stock Sentiment Analyzer Demo ===\n")
    
    for i, text in enumerate(test_texts, 1):
        print(f"--- Example {i} ---")
        print(f"Text: {text.strip()}\n")
        
        # Analyze the text
        signals = analyzer.analyze_text(text)
        
        # Display results
        print(analyzer.format_signals(signals))
        print("=" * 50 + "\n")

if __name__ == "__main__":
    main()
