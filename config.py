#!/usr/bin/env python3
"""
Configuration settings for Stock Sentiment Analyzer
"""

import os
from typing import Dict, Any

class Config:
    """Configuration class for the stock sentiment analyzer."""
    
    # API Settings
    OPENAI_API_KEY: str = os.getenv('OPENAI_API_KEY', '')
    OPENAI_MODEL: str = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
    OPENAI_TEMPERATURE: float = float(os.getenv('OPENAI_TEMPERATURE', '0.3'))
    OPENAI_MAX_TOKENS: int = int(os.getenv('OPENAI_MAX_TOKENS', '500'))
    
    # Analysis Settings
    MAX_TEXT_AGE_DAYS: int = int(os.getenv('MAX_TEXT_AGE_DAYS', '30'))
    DEFAULT_CONFIDENCE_THRESHOLD: float = float(os.getenv('DEFAULT_CONFIDENCE_THRESHOLD', '0.4'))  # Lowered from 0.6
    MIN_CONFIDENCE_FOR_SIGNAL: float = float(os.getenv('MIN_CONFIDENCE_FOR_SIGNAL', '0.3'))  # Lowered from 0.5
    
    # Trading Settings
    MAX_BUY_PERCENTAGE: float = float(os.getenv('MAX_BUY_PERCENTAGE', '10.0'))
    MIN_BUY_PERCENTAGE: float = float(os.getenv('MIN_BUY_PERCENTAGE', '0.1'))
    MAX_TIMEFRAME_DAYS: int = int(os.getenv('MAX_TIMEFRAME_DAYS', '365'))
    MIN_TIMEFRAME_DAYS: int = int(os.getenv('MIN_TIMEFRAME_DAYS', '1'))
    
    # Stock Symbol Settings
    STOCK_SYMBOL_FILE: str = os.getenv('STOCK_SYMBOL_FILE', 'stock_symbols.txt')
    ENABLE_SYMBOL_VALIDATION: bool = os.getenv('ENABLE_SYMBOL_VALIDATION', 'true').lower() == 'true'
    
    # Output Settings
    DEFAULT_OUTPUT_FORMAT: str = os.getenv('DEFAULT_OUTPUT_FORMAT', 'text')  # text, csv, json
    INCLUDE_SOURCE_TEXT: bool = os.getenv('INCLUDE_SOURCE_TEXT', 'true').lower() == 'true'
    MAX_SOURCE_TEXT_LENGTH: int = int(os.getenv('MAX_SOURCE_TEXT_LENGTH', '500'))
    
    # Logging Settings
    LOG_LEVEL: str = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE: str = os.getenv('LOG_FILE', 'sentiment_analyzer.log')
    
    @classmethod
    def get_openai_config(cls) -> Dict[str, Any]:
        """Get OpenAI configuration as dictionary."""
        return {
            'model': cls.OPENAI_MODEL,
            'temperature': cls.OPENAI_TEMPERATURE,
            'max_tokens': cls.OPENAI_MAX_TOKENS
        }
    
    @classmethod
    def get_analysis_config(cls) -> Dict[str, Any]:
        """Get analysis configuration as dictionary."""
        return {
            'max_text_age_days': cls.MAX_TEXT_AGE_DAYS,
            'confidence_threshold': cls.DEFAULT_CONFIDENCE_THRESHOLD,
            'min_confidence_for_signal': cls.MIN_CONFIDENCE_FOR_SIGNAL
        }
    
    @classmethod
    def get_trading_config(cls) -> Dict[str, Any]:
        """Get trading configuration as dictionary."""
        return {
            'max_buy_percentage': cls.MAX_BUY_PERCENTAGE,
            'min_buy_percentage': cls.MIN_BUY_PERCENTAGE,
            'max_timeframe_days': cls.MAX_TIMEFRAME_DAYS,
            'min_timeframe_days': cls.MIN_TIMEFRAME_DAYS
        }
    
    @classmethod
    def validate_config(cls) -> bool:
        """Validate configuration settings."""
        errors = []
        
        if not cls.OPENAI_API_KEY:
            errors.append("OPENAI_API_KEY is required")
        
        if cls.MAX_BUY_PERCENTAGE <= cls.MIN_BUY_PERCENTAGE:
            errors.append("MAX_BUY_PERCENTAGE must be greater than MIN_BUY_PERCENTAGE")
        
        if cls.MAX_TIMEFRAME_DAYS <= cls.MIN_TIMEFRAME_DAYS:
            errors.append("MAX_TIMEFRAME_DAYS must be greater than MIN_TIMEFRAME_DAYS")
        
        if not (0.0 <= cls.DEFAULT_CONFIDENCE_THRESHOLD <= 1.0):
            errors.append("DEFAULT_CONFIDENCE_THRESHOLD must be between 0.0 and 1.0")
        
        if not (0.0 <= cls.OPENAI_TEMPERATURE <= 2.0):
            errors.append("OPENAI_TEMPERATURE must be between 0.0 and 2.0")
        
        if errors:
            print("Configuration errors:")
            for error in errors:
                print(f"  - {error}")
            return False
        
        return True
    
    @classmethod
    def print_config(cls):
        """Print current configuration."""
        print("=== Current Configuration ===")
        print(f"OpenAI Model: {cls.OPENAI_MODEL}")
        print(f"OpenAI Temperature: {cls.OPENAI_TEMPERATURE}")
        print(f"Max Text Age: {cls.MAX_TEXT_AGE_DAYS} days")
        print(f"Confidence Threshold: {cls.DEFAULT_CONFIDENCE_THRESHOLD}")
        print(f"Min Confidence for Signal: {cls.MIN_CONFIDENCE_FOR_SIGNAL}")
        print(f"Buy Percentage Range: {cls.MIN_BUY_PERCENTAGE}% - {cls.MAX_BUY_PERCENTAGE}%")
        print(f"Timeframe Range: {cls.MIN_TIMEFRAME_DAYS} - {cls.MAX_TIMEFRAME_DAYS} days")
        print(f"Symbol Validation: {'Enabled' if cls.ENABLE_SYMBOL_VALIDATION else 'Disabled'}")
        print(f"Output Format: {cls.DEFAULT_OUTPUT_FORMAT}")
        print(f"Log Level: {cls.LOG_LEVEL}")

if __name__ == "__main__":
    # Print configuration and validate
    Config.print_config()
    print()
    
    if Config.validate_config():
        print("✓ Configuration is valid")
    else:
        print("✗ Configuration has errors")
