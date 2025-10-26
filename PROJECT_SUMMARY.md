# Stock Sentiment Analyzer - Project Summary

## Overview
A comprehensive Python program that analyzes text for stock trading signals using OpenAI's GPT models. The system determines if text suggests buying a stock and generates buy/sell orders with timeframes, confidence scores, and date validation.

## Project Structure

### Core Files
- **`stock_sentiment_analyzer.py`** - Main analyzer class with sentiment analysis and signal generation
- **`batch_analyzer.py`** - Batch processing capabilities with CSV/JSON export
- **`cli.py`** - Command-line interface for easy usage
- **`config.py`** - Configuration management with environment variables

### Example and Test Files
- **`example_usage.py`** - Basic usage examples
- **`real_world_examples.py`** - Comprehensive real-world scenarios
- **`test_installation.py`** - Installation verification script
- **`sample_input.json`** - Sample input for batch processing

### Setup and Documentation
- **`setup.py`** - Automated setup script
- **`requirements.txt`** - Python dependencies
- **`README.md`** - Comprehensive documentation
- **`.env.example`** - Environment variable template

## Key Features Implemented

### 1. Sentiment Analysis
- Uses OpenAI's GPT-3.5-turbo model for text analysis
- Extracts trading sentiment (bullish, bearish, neutral)
- Provides confidence scores for each analysis

### 2. Stock Symbol Extraction
- Automatically identifies stock symbols in text
- Validates against a comprehensive list of common stocks
- Supports various formats (e.g., AAPL, $AAPL, Apple (AAPL))

### 3. Date Validation
- Extracts dates from text using multiple patterns
- Filters out outdated information based on configurable timeframes
- Supports various date formats (MM/DD/YYYY, YYYY-MM-DD, etc.)

### 4. Trading Signal Generation
- Generates buy/sell recommendations with percentages
- Provides timeframes for holding positions
- Includes confidence scores and reasoning

### 5. Batch Processing
- Process multiple texts simultaneously
- Export results to CSV and JSON formats
- Generate summary statistics and reports

### 6. Command Line Interface
- Easy-to-use CLI for quick analysis
- Support for text input, file input, and batch processing
- Multiple output formats (text, JSON)

## Usage Examples

### Basic Analysis
```python
from stock_sentiment_analyzer import StockSentimentAnalyzer

analyzer = StockSentimentAnalyzer()
signals = analyzer.analyze_text("Apple (AAPL) earnings beat expectations!")
print(analyzer.format_signals(signals))
```

### Command Line
```bash
python cli.py --text "Apple (AAPL) is doing great! Buy now!"
python cli.py --batch sample_input.json --output results.csv
```

### Batch Processing
```python
from batch_analyzer import BatchStockAnalyzer

batch_analyzer = BatchStockAnalyzer()
results = batch_analyzer.analyze_texts(texts)
csv_file = batch_analyzer.export_to_csv()
```

## Configuration Options

The system supports extensive configuration through environment variables:

- **API Settings**: OpenAI model, temperature, max tokens
- **Analysis Settings**: Text age limits, confidence thresholds
- **Trading Settings**: Buy/sell percentage limits, timeframe ranges
- **Output Settings**: Format preferences, text length limits

## Real-World Use Cases

The system is designed to handle various types of financial text:

1. **News Articles** - Financial news and earnings reports
2. **Social Media** - Reddit, Twitter, LinkedIn posts
3. **Earnings Calls** - Transcript analysis
4. **Analyst Reports** - Research and recommendations
5. **Mixed Content** - Batch processing from multiple sources

## Output Format

Each trading signal includes:
- Stock symbol
- Timeframe (days)
- Buy percentage (portfolio allocation)
- Sell percentage (position size)
- Confidence score (0.0-1.0)
- Source text snippet
- Analysis timestamp
- Validity status

## Installation and Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Set OpenAI API key: `export OPENAI_API_KEY=your_key`
3. Run setup: `python setup.py`
4. Test installation: `python test_installation.py`

## Future Enhancements

Potential improvements for the system:

1. **Additional LLM Support** - Support for other language models
2. **Real-time Data** - Integration with live market data
3. **Portfolio Integration** - Connect with trading platforms
4. **Advanced Analytics** - Historical performance tracking
5. **Web Interface** - Browser-based UI for easier usage
6. **API Endpoints** - REST API for external integration

## Technical Notes

- Built with Python 3.7+
- Uses OpenAI's GPT models for sentiment analysis
- Supports both single and batch processing
- Configurable through environment variables
- Includes comprehensive error handling
- Designed for extensibility and customization

## Security Considerations

- API keys should be stored securely in environment variables
- Text data is sent to OpenAI's servers for analysis
- Consider data privacy implications for sensitive information
- Implement rate limiting for production use

## License and Usage

This project is provided for educational and research purposes. Always conduct your own research before making investment decisions. The system is designed to be conservative in its recommendations and should be used as one input among many in investment decision-making.

