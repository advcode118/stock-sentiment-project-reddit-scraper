#!/usr/bin/env python3
"""
Test script for free API options
"""

from multi_api_analyzer import MultiAPIStockSentimentAnalyzer

def test_demo_mode():
    """Test demo mode (no API key needed)."""
    print("=== Testing Demo Mode ===")
    try:
        analyzer = MultiAPIStockSentimentAnalyzer(api_provider="demo")
        
        test_text = "Apple (AAPL) just announced amazing Q4 earnings that beat expectations by 15%!"
        signals = analyzer.analyze_text(test_text)
        
        print(f"Text: {test_text}")
        print(analyzer.format_signals(signals))
        print("✅ Demo mode works!")
        return True
        
    except Exception as e:
        print(f"❌ Demo mode failed: {e}")
        return False

def test_huggingface():
    """Test Hugging Face API."""
    print("\n=== Testing Hugging Face API ===")
    try:
        analyzer = MultiAPIStockSentimentAnalyzer(api_provider="huggingface")
        
        test_text = "Tesla (TSLA) reported strong delivery numbers this quarter!"
        signals = analyzer.analyze_text(test_text)
        
        print(f"Text: {test_text}")
        print(analyzer.format_signals(signals))
        print("✅ Hugging Face API works!")
        return True
        
    except Exception as e:
        print(f"❌ Hugging Face API failed: {e}")
        print("💡 Make sure you have HUGGINGFACE_API_KEY in your .env file")
        return False

def main():
    """Run all tests."""
    print("🧪 Testing Free API Options\n")
    
    # Test demo mode (should always work)
    demo_works = test_demo_mode()
    
    # Test Hugging Face (might fail if no API key)
    hf_works = test_huggingface()
    
    print("\n" + "="*50)
    print("📊 Test Results:")
    print(f"Demo Mode: {'✅ Working' if demo_works else '❌ Failed'}")
    print(f"Hugging Face: {'✅ Working' if hf_works else '❌ Failed'}")
    
    if demo_works:
        print("\n🎉 You can use demo mode right now!")
        print("Run: python free_cli.py --text 'Your text here' --api demo")
    
    if hf_works:
        print("\n🚀 You can use Hugging Face API!")
        print("Run: python free_cli.py --text 'Your text here' --api huggingface")
    
    if not hf_works:
        print("\n💡 To use Hugging Face API:")
        print("1. Go to https://huggingface.co/settings/tokens")
        print("2. Create a free token")
        print("3. Add HUGGINGFACE_API_KEY=your_token to .env file")

if __name__ == "__main__":
    main()
