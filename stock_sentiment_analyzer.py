#!/usr/bin/env python3
"""
Stock Sentiment Analyzer

A program that analyzes text for stock trading signals using sentiment analysis.
Determines if text suggests buying a stock and generates buy/sell orders with timeframes.
"""

import os
import re
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import openai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

@dataclass
class TradingSignal:
    """Represents a trading signal with stock, timeframe, and order details."""
    stock_symbol: str
    timeframe_days: int
    buy_percentage: float
    sell_percentage: float
    confidence: float
    source_text: str
    analysis_date: datetime
    is_valid: bool = True

class StockSentimentAnalyzer:
    """Main class for analyzing text sentiment and generating trading signals."""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the analyzer with OpenAI API key."""
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable.")
        
        openai.api_key = self.api_key
        self.client = openai.OpenAI(api_key=self.api_key)
        
        # Common stock symbols for validation
        self.stock_symbols = self._load_stock_symbols()
        
    def _load_stock_symbols(self) -> set:
        """Load a set of common stock symbols for validation."""
        # This is a basic set - in production, you'd want a more comprehensive list
        return {
            'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'META', 'NVDA', 'NFLX',
            'AMD', 'INTC', 'ORCL', 'CRM', 'ADBE', 'PYPL', 'UBER', 'LYFT',
            'SPOT', 'SQ', 'ROKU', 'ZM', 'DOCU', 'SNOW', 'PLTR', 'CRWD',
            'OKTA', 'DDOG', 'NET', 'ESTC', 'MDB', 'WDAY', 'TEAM', 'NOW'
        }
    
    def extract_stock_symbols(self, text: str) -> List[str]:
        """Extract potential stock symbols from text."""
        # Pattern to match stock symbols (1-5 uppercase letters)
        pattern = r'\b[A-Z]{1,5}\b'
        potential_symbols = re.findall(pattern, text.upper())
        
        # Filter to known stock symbols
        valid_symbols = [symbol for symbol in potential_symbols if symbol in self.stock_symbols]
        return valid_symbols
    
    def extract_date(self, text: str) -> Optional[datetime]:
        """Extract date from text if present."""
        # Simple date patterns
        date_patterns = [
            r'(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',  # MM/DD/YYYY or MM-DD-YYYY
            r'(\d{4}[/-]\d{1,2}[/-]\d{1,2})',  # YYYY/MM/DD or YYYY-MM-DD
            r'(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4}',  # Month DD, YYYY
        ]
        
        for pattern in date_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                try:
                    date_str = match.group(1)
                    # Try different date formats
                    for fmt in ['%m/%d/%Y', '%m-%d-%Y', '%Y/%m/%d', '%Y-%m-%d', '%B %d, %Y']:
                        try:
                            return datetime.strptime(date_str, fmt)
                        except ValueError:
                            continue
                except:
                    continue
        
        return None
    
    def is_recent_text(self, text: str, max_days: int = 30) -> bool:
        """Check if text is from a reasonable time frame."""
        extracted_date = self.extract_date(text)
        if not extracted_date:
            # If no date found, assume it's recent
            return True
        
        days_ago = (datetime.now() - extracted_date).days
        return days_ago <= max_days
    
    def analyze_sentiment_with_llm(self, text: str) -> Dict:
        """Use OpenAI API to analyze sentiment and extract trading signals."""
        
        prompt = f"""
        Analyze the following text for stock trading sentiment and extract trading signals.
        
        Text: "{text}"
        
        Please respond with a JSON object containing:
        {{
            "sentiment": "bullish", "bearish", or "neutral",
            "confidence": 0.0-1.0,
            "suggests_buy": true/false,
            "timeframe_days": number of days to hold (1-365),
            "buy_percentage": percentage of portfolio to buy (0.1-10.0),
            "sell_percentage": percentage of position to sell (0.1-100.0),
            "reasoning": "brief explanation of the analysis"
        }}
        
        Guidelines:
        - Only suggest buying if the text clearly indicates positive sentiment about a specific stock
        - Timeframe should be reasonable (1-365 days)
        - Buy percentage should be conservative (0.1-10% of portfolio)
        - Sell percentage should be based on position size
        - Be conservative with confidence scores
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a financial analyst specializing in sentiment analysis for stock trading. Always respond with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=500
            )
            
            result = json.loads(response.choices[0].message.content)
            return result
            
        except Exception as e:
            print(f"Error in LLM analysis: {e}")
            return {
                "sentiment": "neutral",
                "confidence": 0.0,
                "suggests_buy": False,
                "timeframe_days": 0,
                "buy_percentage": 0.0,
                "sell_percentage": 0.0,
                "reasoning": f"Error in analysis: {str(e)}"
            }
    
    def analyze_text(self, text: str, max_age_days: int = 30) -> List[TradingSignal]:
        """Main method to analyze text and generate trading signals."""
        
        # Check if text is recent enough
        if not self.is_recent_text(text, max_age_days):
            print(f"Text is older than {max_age_days} days, skipping analysis.")
            return []
        
        # Extract stock symbols
        stock_symbols = self.extract_stock_symbols(text)
        if not stock_symbols:
            print("No valid stock symbols found in text.")
            return []
        
        # Analyze sentiment
        sentiment_analysis = self.analyze_sentiment_with_llm(text)
        
        signals = []
        
        # Generate signals for each stock symbol found
        for symbol in stock_symbols:
            if sentiment_analysis.get('suggests_buy', False):
                signal = TradingSignal(
                    stock_symbol=symbol,
                    timeframe_days=sentiment_analysis.get('timeframe_days', 30),
                    buy_percentage=sentiment_analysis.get('buy_percentage', 1.0),
                    sell_percentage=sentiment_analysis.get('sell_percentage', 50.0),
                    confidence=sentiment_analysis.get('confidence', 0.5),
                    source_text=text[:200] + "..." if len(text) > 200 else text,
                    analysis_date=datetime.now(),
                    is_valid=True
                )
                signals.append(signal)
        
        return signals
    
    def format_signals(self, signals: List[TradingSignal]) -> str:
        """Format trading signals for display."""
        if not signals:
            return "No trading signals generated."
        
        output = "=== TRADING SIGNALS ===\n\n"
        
        for i, signal in enumerate(signals, 1):
            output += f"Signal #{i}:\n"
            output += f"  Stock: {signal.stock_symbol}\n"
            output += f"  Timeframe: {signal.timeframe_days} days\n"
            output += f"  Buy Order: {signal.buy_percentage}% of portfolio\n"
            output += f"  Sell Order: {signal.sell_percentage}% of position\n"
            output += f"  Confidence: {signal.confidence:.2f}\n"
            output += f"  Analysis Date: {signal.analysis_date.strftime('%Y-%m-%d %H:%M:%S')}\n"
            output += f"  Source: {signal.source_text}\n"
            output += f"  Valid: {'Yes' if signal.is_valid else 'No'}\n\n"
        
        return output

def main():
    """Main function for testing the analyzer."""
    try:
        # Initialize analyzer
        analyzer = StockSentimentAnalyzer()
        
        # Example text for testing
        test_text = """
        Apple (AAPL) just announced amazing Q4 earnings that beat expectations by 15%. 
        The new iPhone sales are through the roof and their services revenue is growing rapidly. 
        I think this is a great buying opportunity for the next 3-6 months. 
        The stock should see significant upside from current levels.
        """
        
        print("Analyzing text for trading signals...")
        print(f"Text: {test_text}\n")
        
        # Analyze the text
        signals = analyzer.analyze_text(test_text)
        
        # Display results
        print(analyzer.format_signals(signals))
        
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure to set your OPENAI_API_KEY environment variable.")

if __name__ == "__main__":
    main()
