#!/usr/bin/env python3
"""
Hugging Face Stock Sentiment Analyzer

A program that analyzes text for stock trading signals using Hugging Face models.
Determines if text suggests buying a stock and generates buy/sell orders with timeframes.
"""

import os
import re
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import requests

# Load environment variables (optional)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv not available, continue without it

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

class HuggingFaceSentimentAnalyzer:
    """Main class for analyzing text sentiment using Hugging Face models."""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the analyzer with Hugging Face API key."""
        self.api_key = api_key or os.getenv('HUGGINGFACE_API_KEY')
        if not self.api_key:
            raise ValueError("Hugging Face API key is required. Set HUGGINGFACE_API_KEY environment variable.")
        
        # Hugging Face API endpoint
        self.api_url = "https://api-inference.huggingface.co/models"
        
        # Common stock symbols for validation
        self.stock_symbols = self._load_stock_symbols()
        
    def _load_stock_symbols(self) -> set:
        """Load a set of common stock symbols for validation."""
        return {
            'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'META', 'NVDA', 'NFLX',
            'AMD', 'INTC', 'ORCL', 'CRM', 'ADBE', 'PYPL', 'UBER', 'LYFT',
            'SPOT', 'SQ', 'ROKU', 'ZM', 'DOCU', 'SNOW', 'PLTR', 'CRWD',
            'OKTA', 'DDOG', 'NET', 'ESTC', 'MDB', 'WDAY', 'TEAM', 'NOW',
            'GME', 'AMC', 'BB', 'NOK', 'JNJ', 'PG', 'KO', 'WMT', 'JPM'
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
    
    def split_text_for_model(self, text: str, max_tokens: int = 500) -> List[str]:
        """Split text into chunks that fit within model's token limit."""
        words = text.split()
        if len(words) <= max_tokens:
            return [text]
        
        # Split into chunks
        chunks = []
        current_chunk = []
        current_length = 0
        
        for word in words:
            # Add 1 for space if not first word
            word_length = len(word) + (1 if current_length > 0 else 0)
            
            if current_length + word_length <= max_tokens:
                current_chunk.append(word)
                current_length += word_length
            else:
                # Save current chunk and start new one
                if current_chunk:
                    chunks.append(" ".join(current_chunk))
                current_chunk = [word]
                current_length = len(word)
        
        # Add the last chunk
        if current_chunk:
            chunks.append(" ".join(current_chunk))
        
        return chunks

    def analyze_sentiment_with_huggingface(self, text: str) -> Dict:
        """Use Hugging Face API to analyze sentiment and extract trading signals."""
        
        # Split text into chunks that fit the model's token limit
        text_chunks = self.split_text_for_model(text, max_tokens=500)
        
        # Use a financial sentiment analysis model
        model_name = "ProsusAI/finbert"
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        # Analyze each chunk and combine results
        all_sentiments = []
        all_confidences = []
        
        for i, chunk in enumerate(text_chunks):
            try:
                payload = {
                    "inputs": chunk,
                    "parameters": {
                        "return_all_scores": True
                    }
                }
                
                response = requests.post(
                    f"{self.api_url}/{model_name}",
                    headers=headers,
                    json=payload,
                    timeout=30
                )
                
                if response.status_code == 200:
                    results = response.json()
                    
                    if isinstance(results, list) and len(results) > 0:
                        sentiment_scores = results[0]
                        best_sentiment = max(sentiment_scores, key=lambda x: x['score'])
                        all_sentiments.append(best_sentiment['label'].lower())
                        all_confidences.append(best_sentiment['score'])
                    else:
                        print(f"Warning: Unexpected response format for chunk {i+1}")
                        
                else:
                    print(f"Warning: API error for chunk {i+1}: {response.status_code}")
                    
            except Exception as e:
                print(f"Warning: Error analyzing chunk {i+1}: {e}")
                continue
        
        # Combine results from all chunks
        if not all_sentiments:
            return {
                "sentiment": "neutral",
                "confidence": 0.0,
                "suggests_buy": False,
                "timeframe_days": 0,
                "buy_percentage": 0.0,
                "sell_percentage": 0.0,
                "reasoning": "No valid sentiment analysis from any chunk"
            }
        
        # Calculate weighted average sentiment
        sentiment_counts = {}
        total_confidence = 0
        
        for sentiment, confidence in zip(all_sentiments, all_confidences):
            if sentiment not in sentiment_counts:
                sentiment_counts[sentiment] = 0
            sentiment_counts[sentiment] += confidence
            total_confidence += confidence
        
        # Find the dominant sentiment
        dominant_sentiment = max(sentiment_counts, key=sentiment_counts.get)
        avg_confidence = total_confidence / len(all_confidences)
        
        # Map sentiment to trading signals - more sensitive to bullish signals
        if dominant_sentiment in ['positive', 'bullish', 'neutral']:  # Include neutral as potentially bullish
            # For neutral sentiment, only suggest buy if confidence is decent
            if dominant_sentiment == 'neutral' and avg_confidence > 0.4:
                suggests_buy = True
                buy_percentage = min(avg_confidence * 3, 3.0)  # Lower max for neutral
                timeframe_days = int(15 + avg_confidence * 30)  # Shorter timeframe for neutral
                sell_percentage = 50.0
            elif dominant_sentiment in ['positive', 'bullish']:
                suggests_buy = True
                buy_percentage = min(avg_confidence * 5, 5.0)  # Max 5% of portfolio
                timeframe_days = int(30 + avg_confidence * 60)  # 30-90 days
                sell_percentage = 50.0
            else:
                suggests_buy = False
                buy_percentage = 0.0
                timeframe_days = 0
                sell_percentage = 0.0
        elif dominant_sentiment in ['negative', 'bearish']:
            suggests_buy = False
            buy_percentage = 0.0
            timeframe_days = 0
            sell_percentage = 100.0
        else:  # unknown sentiment
            suggests_buy = False
            buy_percentage = 0.0
            timeframe_days = 0
            sell_percentage = 0.0
        
        return {
            "sentiment": dominant_sentiment,
            "confidence": avg_confidence,
            "suggests_buy": suggests_buy,
            "timeframe_days": timeframe_days,
            "buy_percentage": buy_percentage,
            "sell_percentage": sell_percentage,
            "reasoning": f"Sentiment analysis using {model_name} model (analyzed {len(text_chunks)} chunks)"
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
        sentiment_analysis = self.analyze_sentiment_with_huggingface(text)
        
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
        
        output = "=== TRADING SIGNALS (Hugging Face Analysis) ===\n\n"
        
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
        analyzer = HuggingFaceSentimentAnalyzer()
        
        # Example text for testing
        test_text = """
        Apple (AAPL) just announced amazing Q4 earnings that beat expectations by 15%. 
        The new iPhone sales are through the roof and their services revenue is growing rapidly. 
        I think this is a great buying opportunity for the next 3-6 months. 
        The stock should see significant upside from current levels.
        """
        
        print("Analyzing text for trading signals using Hugging Face...")
        print(f"Text: {test_text}\n")
        
        # Analyze the text
        signals = analyzer.analyze_text(test_text)
        
        # Display results
        print(analyzer.format_signals(signals))
        
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure to set your HUGGINGFACE_API_KEY environment variable.")

if __name__ == "__main__":
    main()
