#!/usr/bin/env python3
"""
Test Hugging Face Integration

Simple test to verify that Hugging Face API is working correctly.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_huggingface_api():
    """Test Hugging Face API connection."""
    print("🧪 Testing Hugging Face API Integration...")
    print("=" * 50)
    
    # Check API key
    api_key = os.getenv('HUGGINGFACE_API_KEY')
    if not api_key:
        print("❌ HUGGINGFACE_API_KEY not found in environment variables")
        print("💡 Please set your Hugging Face API key in the .env file")
        return False
    
    print(f"✅ API key found: {api_key[:10]}...")
    
    try:
        # Test basic sentiment analysis
        from huggingface_sentiment_analyzer import HuggingFaceSentimentAnalyzer
        
        print("🔍 Initializing analyzer...")
        analyzer = HuggingFaceSentimentAnalyzer()
        
        # Test with simple text
        test_text = "Apple (AAPL) is doing great! Strong buy recommendation."
        print(f"📝 Testing with: {test_text}")
        
        print("⏳ Analyzing sentiment...")
        signals = analyzer.analyze_text(test_text)
        
        if signals:
            print("✅ Analysis successful!")
            print(analyzer.format_signals(signals))
            return True
        else:
            print("⚠️  Analysis completed but no signals generated")
            return True
            
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        print("\n💡 Possible solutions:")
        print("1. Check your internet connection")
        print("2. Verify your Hugging Face API key is correct")
        print("3. Make sure you have the required packages installed")
        print("4. Try again in a few minutes (API might be temporarily down)")
        return False

def main():
    """Main test function."""
    print("🚀 Hugging Face Integration Test")
    print("=" * 50)
    
    success = test_huggingface_api()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 TEST PASSED! Your Hugging Face integration is working!")
        print("You can now use the stock sentiment analyzer.")
    else:
        print("❌ TEST FAILED! Please fix the issues above.")
        print("Run 'python easy_setup_huggingface.py' to set up properly.")

if __name__ == "__main__":
    main()
