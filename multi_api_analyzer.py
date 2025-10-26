#!/usr/bin/env python3
"""
Multi-API Stock Sentiment Analyzer
Supports multiple free APIs: Hugging Face, Google Cloud Natural Language, and OpenAI
"""

import os
import re
import json
import requests
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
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

class MultiAPIStockSentimentAnalyzer:
    """Main class for analyzing text sentiment using multiple free APIs."""
    
    def __init__(self, api_provider: str = "huggingface", api_key: Optional[str] = None):
        """
        Initialize the analyzer with specified API provider.
        
        Args:
            api_provider: "huggingface", "google", or "openai"
            api_key: API key for the provider (optional, will use env vars)
        """
        self.api_provider = api_provider.lower()
        self.api_key = api_key
        self.client = None
        
        # Set up API client based on provider
        if self.api_provider == "huggingface":
            self.api_key = api_key or os.getenv('HUGGINGFACE_API_KEY')
            if not self.api_key:
                print("Warning: No Hugging Face API key found. Using demo mode.")
                self.api_key = "demo"
        elif self.api_provider == "google":
            self.api_key = api_key or os.getenv('GOOGLE_CLOUD_API_KEY')
            if not self.api_key:
                raise ValueError("Google Cloud API key is required. Set GOOGLE_CLOUD_API_KEY environment variable.")
        elif self.api_provider == "openai":
            self.api_key = api_key or os.getenv('OPENAI_API_KEY')
            if not self.api_key:
                raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable.")
            try:
                import openai
                openai.api_key = self.api_key
                self.client = openai.OpenAI(api_key=self.api_key)
            except ImportError:
                raise ImportError("OpenAI package not installed. Run: pip install openai")
        else:
            raise ValueError(f"Unsupported API provider: {api_provider}")
        
        # Common stock symbols for validation
        self.stock_symbols = self._load_stock_symbols()
        
    def _load_stock_symbols(self) -> set:
        """Load a set of common stock symbols for validation."""
        return {
            'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'META', 'NVDA', 'NFLX',
            'AMD', 'INTC', 'ORCL', 'CRM', 'ADBE', 'PYPL', 'UBER', 'LYFT',
            'SPOT', 'SQ', 'ROKU', 'ZM', 'DOCU', 'SNOW', 'PLTR', 'CRWD',
            'OKTA', 'DDOG', 'NET', 'ESTC', 'MDB', 'WDAY', 'TEAM', 'NOW',
            'BABA', 'JD', 'PDD', 'NIO', 'XPEV', 'LI', 'BIDU', 'TME',
            'V', 'MA', 'JPM', 'BAC', 'WFC', 'GS', 'MS', 'C',
            'JNJ', 'PFE', 'UNH', 'ABBV', 'MRK', 'TMO', 'ABT', 'DHR',
            # Quantum computing stocks mentioned in the text
            'QBTS', 'QUBT', 'RGTI', 'IONQ'
        }
    
    def extract_stock_symbols(self, text: str) -> List[str]:
        """Extract potential stock symbols from text."""
        # Pattern to match stock symbols (1-5 uppercase letters)
        pattern = r'\b[A-Z]{1,5}\b'
        potential_symbols = re.findall(pattern, text.upper())
        
        # Filter to known stock symbols and remove common false positives
        common_words = {'NOW', 'THE', 'AND', 'FOR', 'ARE', 'BUT', 'NOT', 'YOU', 'ALL', 'CAN', 'HAD', 'HER', 'WAS', 'ONE', 'OUR', 'OUT', 'DAY', 'GET', 'HAS', 'HIM', 'HIS', 'HOW', 'ITS', 'MAY', 'NEW', 'OLD', 'SEE', 'TWO', 'WAY', 'WHO', 'BOY', 'DID', 'MAN', 'MEN', 'PUT', 'SAY', 'SHE', 'TOO', 'USE', 'WAS', 'WILL', 'WITH', 'YEAR', 'YOUR', 'ABLE', 'ABOUT', 'AFTER', 'AGAIN', 'BEEN', 'BEFORE', 'BEING', 'BELOW', 'BETWEEN', 'BOTH', 'CAME', 'COME', 'COULD', 'EACH', 'EVERY', 'FROM', 'GIVE', 'GOOD', 'HAND', 'HERE', 'HIGH', 'INTO', 'JUST', 'KNOW', 'LIFE', 'LONG', 'LOOK', 'MADE', 'MAKE', 'MOST', 'MOVE', 'MUST', 'NEED', 'ONLY', 'OVER', 'PLACE', 'SAID', 'SAME', 'SEEM', 'SHOW', 'SIDE', 'SOME', 'SUCH', 'TAKE', 'THAN', 'THAT', 'THEM', 'THEN', 'THERE', 'THEY', 'THIS', 'TIME', 'UNDER', 'VERY', 'WANT', 'WELL', 'WENT', 'WERE', 'WHAT', 'WHEN', 'WHERE', 'WHICH', 'WHILE', 'WHITE', 'WHOLE', 'WHOSE', 'WORK', 'YEAR', 'YEARS', 'YOUNG', 'YOURS'}
        
        valid_symbols = []
        for symbol in potential_symbols:
            if symbol in self.stock_symbols and symbol not in common_words:
                valid_symbols.append(symbol)
        
        return valid_symbols
    
    def extract_date(self, text: str) -> Optional[datetime]:
        """Extract date from text if present."""
        date_patterns = [
            r'(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            r'(\d{4}[/-]\d{1,2}[/-]\d{1,2})',
            r'(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4}',
        ]
        
        for pattern in date_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                try:
                    date_str = match.group(1)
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
            return True
        
        days_ago = (datetime.now() - extracted_date).days
        return days_ago <= max_days
    
    def analyze_sentiment_huggingface(self, text: str) -> Dict:
        """Analyze sentiment using Hugging Face API with improved logic."""
        if self.api_key == "demo":
            # Demo mode - return mock analysis
            return self._demo_sentiment_analysis(text)
        
        try:
            # Use Hugging Face Inference API for sentiment analysis
            API_URL = "https://api-inference.huggingface.co/models/cardiffnlp/twitter-roberta-base-sentiment-latest"
            headers = {"Authorization": f"Bearer {self.api_key}"}
            
            def query(payload):
                response = requests.post(API_URL, headers=headers, json=payload)
                return response.json()
            
            # Get sentiment analysis
            sentiment_result = query({"inputs": text})
            
            # Parse sentiment result
            if isinstance(sentiment_result, list) and len(sentiment_result) > 0:
                sentiment_data = sentiment_result[0]
                if isinstance(sentiment_data, list):
                    # Find the highest confidence sentiment
                    best_sentiment = max(sentiment_data, key=lambda x: x['score'])
                    sentiment_label = best_sentiment['label']
                    confidence = best_sentiment['score']
                else:
                    sentiment_label = sentiment_data.get('label', 'NEUTRAL')
                    confidence = sentiment_data.get('score', 0.5)
            else:
                sentiment_label = 'NEUTRAL'
                confidence = 0.5
            
            # Convert sentiment to our format
            if sentiment_label == 'LABEL_2':  # Positive
                sentiment = "bullish"
                suggests_buy = True
            elif sentiment_label == 'LABEL_0':  # Negative
                sentiment = "bearish"
                suggests_buy = False
            else:  # Neutral
                sentiment = "neutral"
                suggests_buy = False
            
            # IMPROVED LOGIC: More intelligent sentiment analysis
            # Check for explicit trading signals in the text
            explicit_buy_signals = ['buy', 'purchase', 'invest', 'long', 'bullish', 'recommend', 'opportunity']
            explicit_sell_signals = ['sell', 'short', 'avoid', 'bearish', 'crash', 'bubble', 'worthless', 'penny']
            
            # Strong bullish indicators (even without explicit buy words)
            strong_bullish_indicators = [
                'undervalued', 'undisputed leader', 'strategic moat', 'breakthrough', 'dominant',
                'supremacy', 'revolutionary', 'game-changing', 'market leader', 'competitive advantage',
                'moat', 'leader', 'pioneer', 'innovator', 'cutting-edge', 'advanced', 'superior',
                'outperform', 'beat expectations', 'strong growth', 'rapid growth', 'significant upside',
                'criminally undervalued', 'massive potential', 'huge opportunity', 'exceptional'
            ]
            
            # Negative indicators for stocks (when mentioned in negative context)
            negative_indicators = [
                'surpassed', 'overtaken', 'beating', 'outperforming', 'declining', 'falling behind',
                'losing market share', 'struggling', 'facing competition', 'under pressure',
                'disappointing', 'weak', 'poor performance', 'losing ground', 'behind', 'trailing'
            ]
            
            text_lower = text.lower()
            has_buy_signals = any(signal in text_lower for signal in explicit_buy_signals)
            has_sell_signals = any(signal in text_lower for signal in explicit_sell_signals)
            has_strong_bullish = any(indicator in text_lower for indicator in strong_bullish_indicators)
            
            # Adjust sentiment based on signals and indicators
            if has_sell_signals and not has_buy_signals and not has_strong_bullish:
                sentiment = "bearish"
                suggests_buy = False
                confidence = max(confidence, 0.6)
            elif (has_buy_signals or has_strong_bullish) and not has_sell_signals:
                sentiment = "bullish"
                suggests_buy = True
                # Boost confidence for strong bullish indicators
                if has_strong_bullish:
                    confidence = max(confidence, 0.7)
                else:
                    confidence = max(confidence, 0.6)
            elif has_buy_signals and has_sell_signals:
                # Mixed signals - prioritize strong bullish indicators
                if has_strong_bullish:
                    sentiment = "bullish"
                    suggests_buy = True
                    confidence = max(confidence, 0.6)
                else:
                    sentiment = "neutral"
                    suggests_buy = False
                    confidence = confidence * 0.8
            elif has_strong_bullish and sentiment == "neutral":
                # Even if sentiment is neutral, strong bullish indicators suggest opportunity
                sentiment = "bullish"
                suggests_buy = True
                confidence = max(confidence, 0.6)
            elif has_strong_bullish and has_sell_signals:
                # Strong bullish indicators override weak sell signals
                sentiment = "bullish"
                suggests_buy = True
                confidence = max(confidence, 0.6)
            
            # Generate trading parameters based on actual sentiment analysis
            if suggests_buy and confidence > 0.5:
                timeframe_days = min(90, max(30, int(confidence * 120)))
                buy_percentage = min(5.0, max(0.5, confidence * 8))
                sell_percentage = 50.0
            else:
                timeframe_days = 0
                buy_percentage = 0.0
                sell_percentage = 0.0
            
            return {
                "sentiment": sentiment,
                "confidence": confidence,
                "suggests_buy": suggests_buy,
                "timeframe_days": timeframe_days,
                "buy_percentage": buy_percentage,
                "sell_percentage": sell_percentage,
                "reasoning": f"Hugging Face analysis: {sentiment} sentiment with {confidence:.2f} confidence, buy signals: {has_buy_signals}, sell signals: {has_sell_signals}, strong bullish indicators: {has_strong_bullish}"
            }
            
        except Exception as e:
            print(f"Error in Hugging Face analysis: {e}")
            return self._demo_sentiment_analysis(text)
    
    def analyze_sentiment_google(self, text: str) -> Dict:
        """Analyze sentiment using Google Cloud Natural Language API."""
        try:
            # Note: This requires Google Cloud Natural Language API to be enabled
            # and proper authentication setup
            from google.cloud import language_v1
            
            client = language_v1.LanguageServiceClient()
            document = language_v1.Document(
                content=text,
                type_=language_v1.Document.Type.PLAIN_TEXT,
            )
            
            # Analyze sentiment
            sentiment = client.analyze_sentiment(request={'document': document}).document_sentiment
            
            # Convert to our format
            if sentiment.score > 0.1:
                sentiment_type = "bullish"
                suggests_buy = True
            elif sentiment.score < -0.1:
                sentiment_type = "bearish"
                suggests_buy = False
            else:
                sentiment_type = "neutral"
                suggests_buy = False
            
            confidence = abs(sentiment.score)
            
            # Generate trading parameters
            if suggests_buy and confidence > 0.3:
                timeframe_days = min(90, max(30, int(confidence * 100)))
                buy_percentage = min(5.0, max(0.5, confidence * 6))
                sell_percentage = 50.0
            else:
                timeframe_days = 0
                buy_percentage = 0.0
                sell_percentage = 0.0
            
            return {
                "sentiment": sentiment_type,
                "confidence": confidence,
                "suggests_buy": suggests_buy,
                "timeframe_days": timeframe_days,
                "buy_percentage": buy_percentage,
                "sell_percentage": sell_percentage,
                "reasoning": f"Google Cloud analysis: {sentiment_type} sentiment with {confidence:.2f} confidence"
            }
            
        except Exception as e:
            print(f"Error in Google Cloud analysis: {e}")
            return self._demo_sentiment_analysis(text)
    
    def analyze_sentiment_openai(self, text: str) -> Dict:
        """Analyze sentiment using OpenAI API."""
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
            print(f"Error in OpenAI analysis: {e}")
            return self._demo_sentiment_analysis(text)
    
    def _demo_sentiment_analysis(self, text: str) -> Dict:
        """Demo sentiment analysis for testing without API keys."""
        # More intelligent sentiment analysis
        positive_words = ['great', 'amazing', 'excellent', 'strong', 'growth', 'beat', 'outperform', 'bullish', 'moon', 'rocket', 'opportunity', 'undervalued', 'solid', 'rapidly', 'significant', 'upside']
        negative_words = ['terrible', 'awful', 'weak', 'decline', 'miss', 'underperform', 'bearish', 'crash', 'drop', 'disappointing', 'avoid', 'worthless', 'bad', 'fall', 'bubble', 'penny', 'slow', 'useless', 'disaster']
        
        # Explicit trading signals
        explicit_buy_signals = ['buy', 'purchase', 'invest', 'long', 'bullish', 'recommend', 'opportunity']
        explicit_sell_signals = ['sell', 'short', 'avoid', 'bearish', 'crash', 'bubble', 'worthless', 'penny']
        
        text_lower = text.lower()
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        has_buy_signals = any(signal in text_lower for signal in explicit_buy_signals)
        has_sell_signals = any(signal in text_lower for signal in explicit_sell_signals)
        
        # Determine sentiment based on explicit signals first, then general sentiment
        if has_sell_signals and not has_buy_signals:
            sentiment = "bearish"
            confidence = 0.7
            suggests_buy = False
        elif has_buy_signals and not has_sell_signals:
            sentiment = "bullish"
            confidence = 0.7
            suggests_buy = True
        elif has_buy_signals and has_sell_signals:
            # Mixed signals - lean bullish if buy signals are present
            sentiment = "bullish"
            confidence = 0.5
            suggests_buy = True
        elif positive_count >= negative_count:  # Changed from > to >= for more sensitivity
            sentiment = "bullish"
            confidence = min(0.8, 0.4 + (positive_count * 0.15))  # Lower base confidence, higher multiplier
            suggests_buy = True
        elif negative_count > positive_count:
            sentiment = "bearish"
            confidence = min(0.8, 0.5 + (negative_count * 0.1))
            suggests_buy = False
        else:
            # Even neutral cases with any positive words get slight bullish bias
            if positive_count > 0:
                sentiment = "bullish"
                confidence = 0.35
                suggests_buy = True
            else:
                sentiment = "neutral"
                confidence = 0.3
                suggests_buy = False
        
        # Generate trading parameters - more sensitive threshold
        if suggests_buy and confidence > 0.3:
            timeframe_days = min(90, max(30, int(confidence * 100)))
            buy_percentage = min(5.0, max(0.5, confidence * 6))
            sell_percentage = 50.0
        else:
            timeframe_days = 0
            buy_percentage = 0.0
            sell_percentage = 0.0
        
        return {
            "sentiment": sentiment,
            "confidence": confidence,
            "suggests_buy": suggests_buy,
            "timeframe_days": timeframe_days,
            "buy_percentage": buy_percentage,
            "sell_percentage": sell_percentage,
            "reasoning": f"Demo analysis: {sentiment} sentiment (positive: {positive_count}, negative: {negative_count}, buy signals: {has_buy_signals}, sell signals: {has_sell_signals})"
        }
    
    def analyze_sentiment_with_api(self, text: str) -> Dict:
        """Analyze sentiment using the configured API provider."""
        if self.api_provider == "huggingface":
            return self.analyze_sentiment_huggingface(text)
        elif self.api_provider == "google":
            return self.analyze_sentiment_google(text)
        elif self.api_provider == "openai":
            return self.analyze_sentiment_openai(text)
        else:
            return self._demo_sentiment_analysis(text)
    
    def analyze_stock_context(self, text: str, stock_symbol: str) -> Dict:
        """Analyze the context around a specific stock mention."""
        text_lower = text.lower()
        symbol_lower = stock_symbol.lower()
        
        # Find all mentions of the stock symbol
        import re
        pattern = r'\b' + re.escape(symbol_lower) + r'\b'
        mentions = list(re.finditer(pattern, text_lower))
        
        if not mentions:
            return {"sentiment": "neutral", "confidence": 0.0, "suggests_buy": False}
        
        # Analyze context around each mention
        bullish_contexts = 0
        bearish_contexts = 0
        total_contexts = 0
        
        for mention in mentions:
            start = max(0, mention.start() - 100)
            end = min(len(text), mention.end() + 100)
            context = text_lower[start:end]
            
            # Check for bullish indicators in context
            bullish_words = ['undervalued', 'leader', 'dominant', 'breakthrough', 'strong', 'growth', 'outperform', 'beat', 'excellent', 'superior', 'advantage', 'moat']
            bearish_words = ['surpassed', 'overtaken', 'beating', 'declining', 'struggling', 'weak', 'poor', 'disappointing', 'losing', 'behind', 'trailing', 'under pressure']
            
            bullish_count = sum(1 for word in bullish_words if word in context)
            bearish_count = sum(1 for word in bearish_words if word in context)
            
            if bullish_count > bearish_count:
                bullish_contexts += 1
            elif bearish_count > bullish_count:
                bearish_contexts += 1
            
            total_contexts += 1
        
        # Determine overall sentiment for this stock
        if bullish_contexts > bearish_contexts:
            sentiment = "bullish"
            confidence = 0.6 + (bullish_contexts / total_contexts) * 0.3
            suggests_buy = True
        elif bearish_contexts > bullish_contexts:
            sentiment = "bearish"
            confidence = 0.6 + (bearish_contexts / total_contexts) * 0.3
            suggests_buy = False
        else:
            sentiment = "neutral"
            confidence = 0.3
            suggests_buy = False
        
        return {
            "sentiment": sentiment,
            "confidence": confidence,
            "suggests_buy": suggests_buy,
            "bullish_contexts": bullish_contexts,
            "bearish_contexts": bearish_contexts,
            "total_contexts": total_contexts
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
        
        # Analyze overall sentiment
        sentiment_analysis = self.analyze_sentiment_with_api(text)
        
        signals = []
        
        # Analyze each stock symbol individually
        for symbol in stock_symbols:
            # Get context-specific analysis for this stock
            stock_analysis = self.analyze_stock_context(text, symbol)
            
            # Only generate signals if both overall sentiment and stock-specific sentiment are positive
            if (sentiment_analysis.get('suggests_buy', False) and stock_analysis['suggests_buy']) or \
               (stock_analysis['suggests_buy'] and stock_analysis['confidence'] > 0.6):
                
                signal = TradingSignal(
                    stock_symbol=symbol,
                    timeframe_days=sentiment_analysis.get('timeframe_days', 30),
                    buy_percentage=sentiment_analysis.get('buy_percentage', 1.0),
                    sell_percentage=sentiment_analysis.get('sell_percentage', 50.0),
                    confidence=stock_analysis['confidence'],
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
        
        output = f"=== TRADING SIGNALS (using {self.api_provider.upper()}) ===\n\n"
        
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
    print("=== Multi-API Stock Sentiment Analyzer ===\n")
    
    # Test with different API providers
    providers = ["huggingface", "demo"]  # Start with free options
    
    test_text = """
    Apple (AAPL) just announced amazing Q4 earnings that beat expectations by 15%. 
    The new iPhone sales are through the roof and their services revenue is growing rapidly. 
    I think this is a great buying opportunity for the next 3-6 months. 
    The stock should see significant upside from current levels.
    """
    
    for provider in providers:
        try:
            print(f"Testing with {provider.upper()} API:")
            print("-" * 40)
            
            # Initialize analyzer
            analyzer = MultiAPIStockSentimentAnalyzer(api_provider=provider)
            
            # Analyze the text
            signals = analyzer.analyze_text(test_text)
            
            # Display results
            print(analyzer.format_signals(signals))
            print("=" * 60 + "\n")
            
        except Exception as e:
            print(f"Error with {provider}: {e}\n")

if __name__ == "__main__":
    main()
