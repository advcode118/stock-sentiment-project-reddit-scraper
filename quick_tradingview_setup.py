#!/usr/bin/env python3
"""
Quick TradingView Setup
Automatically creates TradingView-compatible files from your latest CSV
"""

import os
import glob
import csv
from datetime import datetime

def find_latest_csv():
    """Find the most recent trading signals CSV file."""
    csv_files = glob.glob("trading_signals_*.csv")
    if not csv_files:
        return None
    
    # Sort by modification time, get the most recent
    latest_file = max(csv_files, key=os.path.getmtime)
    return latest_file

def create_tradingview_quick_setup(csv_file: str):
    """Create a quick setup file for TradingView."""
    output_file = f"tradingview_quick_setup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    try:
        with open(csv_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            
            with open(output_file, 'w') as f:
                f.write("=== TRADINGVIEW QUICK SETUP ===\n\n")
                f.write("1. SYMBOLS TO ADD TO WATCHLIST:\n")
                f.write("   Copy these symbols and add them to your TradingView watchlist:\n\n")
                
                symbols = []
                for row in reader:
                    if row['Action'].startswith('BUY'):
                        symbol = row['Stock Symbol']
                        if symbol not in symbols:
                            symbols.append(symbol)
                            f.write(f"   {symbol}\n")
                
                f.write(f"\n2. TOTAL SYMBOLS: {len(symbols)}\n")
                f.write(f"3. CSV SOURCE: {csv_file}\n")
                f.write(f"4. GENERATED: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                f.write("=== HOW TO USE ===\n")
                f.write("1. Go to TradingView.com\n")
                f.write("2. Create a new watchlist\n")
                f.write("3. Add the symbols above\n")
                f.write("4. Set up alerts for each symbol\n")
                f.write("5. Use paper trading to test your signals\n\n")
                
                f.write("=== ALERT SETTINGS SUGGESTED ===\n")
                f.write("- Condition: Price crosses above/below moving average\n")
                f.write("- Timeframe: 1D or 4H\n")
                f.write("- Message: Include symbol and action\n")
        
        print(f"✅ Quick setup file created: {output_file}")
        return output_file
        
    except Exception as e:
        print(f"❌ Error creating quick setup: {e}")
        return None

def main():
    """Main function."""
    print("🔍 Looking for latest trading signals CSV...")
    
    csv_file = find_latest_csv()
    if not csv_file:
        print("❌ No trading signals CSV found!")
        print("   Make sure you have a file named 'trading_signals_*.csv'")
        return
    
    print(f"📁 Found: {csv_file}")
    
    # Create quick setup
    setup_file = create_tradingview_quick_setup(csv_file)
    
    if setup_file:
        print(f"\n✅ Ready for TradingView!")
        print(f"📋 Open: {setup_file}")
        print("\n🚀 Next steps:")
        print("1. Open the setup file")
        print("2. Copy symbols to TradingView watchlist")
        print("3. Set up paper trading")
        print("4. Test your signals!")

if __name__ == "__main__":
    main()
