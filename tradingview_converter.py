#!/usr/bin/env python3
"""
TradingView CSV Converter
Converts trading signals CSV to TradingView-compatible formats
"""

import csv
import json
from datetime import datetime
from typing import List, Dict

def convert_to_tradingview_watchlist(csv_file: str, output_file: str = None) -> str:
    """Convert CSV signals to TradingView watchlist format."""
    if not output_file:
        output_file = f"tradingview_watchlist_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    symbols = []
    
    try:
        with open(csv_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                symbol = row['Stock Symbol']
                if symbol not in symbols:
                    symbols.append(symbol)
        
        # Create TradingView watchlist format
        with open(output_file, 'w') as f:
            f.write("Symbol,Action,Allocation,Confidence,Timeframe\n")
            for symbol in symbols:
                f.write(f"{symbol},BUY,1%,85%,30\n")  # Default values for watchlist
        
        print(f"✅ TradingView watchlist created: {output_file}")
        return output_file
        
    except Exception as e:
        print(f"❌ Error creating watchlist: {e}")
        return None

def convert_to_tradingview_alerts(csv_file: str, output_file: str = None) -> str:
    """Convert CSV signals to TradingView alerts format."""
    if not output_file:
        output_file = f"tradingview_alerts_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    alerts = []
    
    try:
        with open(csv_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['Action'].startswith('BUY'):
                    alert = {
                        "symbol": row['Stock Symbol'],
                        "action": "BUY",
                        "allocation": row['Allocation %'],
                        "confidence": row['Confidence %'],
                        "timeframe": f"{row['Timeframe (Days)']} days",
                        "date": row['Analysis Date'],
                        "message": f"BUY {row['Stock Symbol']} - {row['Allocation %']} allocation, {row['Confidence %']} confidence"
                    }
                    alerts.append(alert)
        
        with open(output_file, 'w') as f:
            json.dump(alerts, f, indent=2)
        
        print(f"✅ TradingView alerts created: {output_file}")
        return output_file
        
    except Exception as e:
        print(f"❌ Error creating alerts: {e}")
        return None

def convert_to_tradingview_import(csv_file: str, output_file: str = None) -> str:
    """Convert CSV signals to TradingView import format (CSV with TradingView columns)."""
    if not output_file:
        output_file = f"tradingview_import_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    try:
        with open(csv_file, 'r', encoding='utf-8') as infile:
            reader = csv.DictReader(infile)
            
            with open(output_file, 'w', newline='', encoding='utf-8') as outfile:
                fieldnames = ['Symbol', 'Action', 'Entry_Price', 'Stop_Loss', 'Take_Profit', 'Notes']
                writer = csv.DictWriter(outfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for row in reader:
                    if row['Action'].startswith('BUY'):
                        # Calculate stop loss and take profit based on confidence
                        confidence = float(row['Confidence %'].replace('%', '')) / 100
                        stop_loss_pct = max(5, 15 - (confidence * 10))  # 5-15% stop loss
                        take_profit_pct = min(50, 20 + (confidence * 30))  # 20-50% take profit
                        
                        writer.writerow({
                            'Symbol': row['Stock Symbol'],
                            'Action': 'BUY',
                            'Entry_Price': 'MARKET',  # Use market price
                            'Stop_Loss': f"{stop_loss_pct:.1f}%",
                            'Take_Profit': f"{take_profit_pct:.1f}%",
                            'Notes': f"Confidence: {row['Confidence %']}, Timeframe: {row['Timeframe (Days)']} days"
                        })
        
        print(f"✅ TradingView import file created: {output_file}")
        return output_file
        
    except Exception as e:
        print(f"❌ Error creating import file: {e}")
        return None

def create_tradingview_script(csv_file: str, output_file: str = None) -> str:
    """Create a Pine Script for TradingView that can be used for alerts."""
    if not output_file:
        output_file = f"tradingview_script_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pine"
    
    symbols = []
    
    try:
        with open(csv_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                symbol = row['Stock Symbol']
                if symbol not in symbols:
                    symbols.append(symbol)
        
        script_content = f"""//@version=5
indicator("Stock Sentiment Signals", overlay=true)

// List of symbols to monitor
symbols = array.from("{", "".join(symbols), "}")

// Check if current symbol is in our list
is_monitored = array.includes(symbols, syminfo.ticker)

// Plot background color when symbol is monitored
bgcolor(is_monitored ? color.new(color.blue, 90) : na, title="Monitored Symbol")

// Add labels for buy signals
if is_monitored
    label.new(bar_index, high, "SENTIMENT SIGNAL", 
              color=color.green, 
              textcolor=color.white, 
              style=label.style_label_down,
              size=size.small)
"""
        
        with open(output_file, 'w') as f:
            f.write(script_content)
        
        print(f"✅ TradingView Pine Script created: {output_file}")
        return output_file
        
    except Exception as e:
        print(f"❌ Error creating Pine Script: {e}")
        return None

def main():
    """Main function to convert CSV to TradingView formats."""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python tradingview_converter.py <csv_file>")
        print("Example: python tradingview_converter.py trading_signals_20251025_165341.csv")
        return
    
    csv_file = sys.argv[1]
    
    print(f"Converting {csv_file} to TradingView formats...")
    
    # Create all formats
    watchlist_file = convert_to_tradingview_watchlist(csv_file)
    alerts_file = convert_to_tradingview_alerts(csv_file)
    import_file = convert_to_tradingview_import(csv_file)
    script_file = create_tradingview_script(csv_file)
    
    print("\n📋 How to use these files:")
    print("1. Watchlist: Import symbols into TradingView watchlist")
    print("2. Alerts: Use for setting up price alerts")
    print("3. Import: Use for manual trade entry")
    print("4. Pine Script: Add to TradingView as custom indicator")

if __name__ == "__main__":
    main()
