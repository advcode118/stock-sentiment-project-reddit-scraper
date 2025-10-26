# Free API Setup Guide

Your stock sentiment analyzer now supports **completely free** APIs! Here are your options:

## 🆓 Option 1: Demo Mode (No API Key Needed)

**Perfect for testing and learning!**

```bash
# Run immediately without any setup
python free_cli.py --text "Apple (AAPL) is doing great!" --api demo
```

This uses a simple keyword-based analysis that works without any API keys.

## 🆓 Option 2: Hugging Face API (Completely Free)

**Best free option with real AI analysis!**

### Step 1: Create Free Hugging Face Account
1. Go to [huggingface.co](https://huggingface.co)
2. Click "Sign Up" and create a free account
3. Verify your email

### Step 2: Get Your Free API Token
1. Go to [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
2. Click "New token"
3. Give it a name like "stock-sentiment"
4. Select "Read" permissions
5. Click "Generate a token"
6. **Copy the token** (starts with `hf_...`)

### Step 3: Set Up Your Environment
```bash
# Create or edit your .env file
nano .env
```

Add this line to your `.env` file:
```
HUGGINGFACE_API_KEY=hf_your_token_here
```

Replace `hf_your_token_here` with your actual token.

### Step 4: Test It
```bash
python free_cli.py --text "Apple (AAPL) is doing great!" --api huggingface
```

## 🆓 Option 3: Google Cloud Natural Language (Free Tier)

**$300 free credits for new users!**

### Step 1: Create Google Cloud Account
1. Go to [cloud.google.com](https://cloud.google.com)
2. Sign up for free (requires credit card but won't charge)
3. You get $300 in free credits

### Step 2: Enable Natural Language API
1. Go to [console.cloud.google.com](https://console.cloud.google.com)
2. Create a new project or select existing one
3. Go to "APIs & Services" > "Library"
4. Search for "Natural Language API"
5. Click "Enable"

### Step 3: Create API Key
1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "API Key"
3. Copy the API key

### Step 4: Set Up Environment
```bash
# Add to your .env file
GOOGLE_CLOUD_API_KEY=your_google_api_key_here
```

### Step 5: Install Google Cloud Library
```bash
pip install google-cloud-language
```

## 🚀 Quick Start (Recommended)

**Start with demo mode to test everything:**

```bash
# 1. Test with demo mode (no setup needed)
python free_cli.py --text "Apple (AAPL) is doing great!" --api demo

# 2. If you want real AI analysis, set up Hugging Face (5 minutes)
# Follow Option 2 above, then:
python free_cli.py --text "Apple (AAPL) is doing great!" --api huggingface
```

## 📊 Comparison of Free Options

| API | Cost | Setup Time | Quality | Best For |
|-----|------|------------|---------|----------|
| Demo Mode | Free | 0 minutes | Basic | Testing, learning |
| Hugging Face | Free | 5 minutes | Good | Real AI analysis |
| Google Cloud | $300 free credits | 15 minutes | Excellent | Production use |

## 🔧 Troubleshooting

### "No API key found" Error
- Make sure your `.env` file is in the project directory
- Check that the API key is correct (no extra spaces)
- For Hugging Face, make sure the token starts with `hf_`

### "API Error" Messages
- **Hugging Face**: Check your internet connection, API key is valid
- **Google Cloud**: Make sure Natural Language API is enabled
- **Demo Mode**: Should always work, no API needed

### Test Your Setup
```bash
# Test demo mode
python free_cli.py --text "Test" --api demo

# Test Hugging Face (if you set it up)
python free_cli.py --text "Test" --api huggingface
```

## 📝 Example Usage

```bash
# Analyze news about Apple
python free_cli.py --text "Apple (AAPL) just announced amazing Q4 earnings that beat expectations by 15%!" --api huggingface

# Analyze social media post
python free_cli.py --text "$TSLA to the moon! 🚀 Tesla just crushed delivery expectations!" --api demo

# Analyze from file
echo "Microsoft (MSFT) continues to show strong growth in their cloud business." > my_text.txt
python free_cli.py --file my_text.txt --api huggingface

# Get JSON output
python free_cli.py --text "NVIDIA (NVDA) is undervalued at current levels" --api huggingface --format json
```

## 🎯 Recommended Workflow

1. **Start with demo mode** to test the system
2. **Set up Hugging Face** for real AI analysis (5 minutes)
3. **Use Google Cloud** if you need the highest quality (optional)

You're all set! The demo mode works immediately, and Hugging Face gives you real AI analysis for free!
