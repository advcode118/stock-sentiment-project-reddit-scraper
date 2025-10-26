#!/usr/bin/env python3
"""
Reddit Scraper for Stock Sentiment Analysis

Scrapes posts from WallStreetBets and other financial subreddits
for sentiment analysis.
"""

# Import praw (optional)
try:
    import praw
    PRAW_AVAILABLE = True
except ImportError:
    PRAW_AVAILABLE = False
    # Create a dummy praw object to avoid errors
    class DummyPraw:
        class Reddit:
            def __init__(self, *args, **kwargs):
                pass
    praw = DummyPraw()
import os
import time
import re
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Set
from dataclasses import dataclass
# Load environment variables (optional)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv not available, continue without it

@dataclass
class RedditPost:
    """Represents a Reddit post with relevant metadata."""
    title: str
    content: str
    author: str
    score: int
    num_comments: int
    created_utc: datetime
    url: str
    subreddit: str
    post_id: str

class RedditScraper:
    """Scraper for Reddit posts from financial subreddits."""
    
    def __init__(self):
        """Initialize Reddit API client."""
        # Reddit API credentials (you'll need to create a Reddit app)
        self.reddit = praw.Reddit(
            client_id=os.getenv('REDDIT_CLIENT_ID'),
            client_secret=os.getenv('REDDIT_CLIENT_SECRET'),
            user_agent=os.getenv('REDDIT_USER_AGENT', 'StockSentimentAnalyzer/1.0')
        )
        
        # Financial subreddits to scrape
        self.financial_subreddits = [
            'wallstreetbets',
            'stocks',
            'investing',
            'SecurityAnalysis',
            'ValueInvesting',
            'StockMarket',
            'dividends',
            'options',
            'SPACs',
            'pennystocks'
        ]
        
        # Comprehensive stock symbols database
        self.stock_symbols = self._load_comprehensive_stock_symbols()
        # Blacklist of common English words
        self.blacklisted_words = self._load_common_words_blacklist()
    
    def _load_comprehensive_stock_symbols(self) -> Set[str]:
        """Load a comprehensive set of stock symbols for detection."""
        return {
            # Major Tech Stocks
            'AAPL', 'MSFT', 'GOOGL', 'GOOG', 'AMZN', 'TSLA', 'META', 'NVDA', 'NFLX',
            'AMD', 'INTC', 'ORCL', 'CRM', 'ADBE', 'PYPL', 'UBER', 'LYFT', 'SPOT',
            'SQ', 'ROKU', 'ZM', 'DOCU', 'SNOW', 'PLTR', 'CRWD', 'OKTA', 'DDOG',
            'SHOP', 'TWLO', 'PINS', 'SNAP', 'TWTR', 'DIS', 'ATVI', 'EA', 'TTWO', 'UBI',
            
            # Financial Stocks
            'JPM', 'BAC', 'WFC', 'C', 'GS', 'MS', 'AXP', 'V', 'MA', 'PYPL',
            'COF', 'USB', 'PNC', 'TFC', 'BK', 'STT', 'BLK', 'SCHW', 'ICE',
            
            # Healthcare & Biotech
            'JNJ', 'PFE', 'UNH', 'ABBV', 'MRK', 'TMO', 'ABT', 'DHR', 'BMY',
            'AMGN', 'GILD', 'BIIB', 'REGN', 'VRTX', 'ILMN', 'MRNA', 'BNTX',
            'NVAX', 'JAZZ', 'INCY', 'CELG', 'BMRN', 'ALNY', 'SGEN', 'EXAS',
            
            # Energy & Utilities
            'XOM', 'CVX', 'COP', 'EOG', 'SLB', 'OXY', 'MPC', 'VLO', 'PSX',
            'NEE', 'DUK', 'AEP', 'EXC', 'XEL', 'SRE', 'PEG',
            
            # Consumer & Retail
            'WMT', 'TGT', 'HD', 'SBUX', 'MCD', 'NKE', 'LULU',
            'EBAY', 'ETSY', 'BABA', 'JD', 'PDD', 'SE', 'MELI',
            
            # Industrial & Materials
            'BA', 'CAT', 'DE', 'GE', 'HON', 'MMM', 'UPS', 'FDX', 'LMT',
            'RTX', 'NOC', 'GD', 'LHX', 'TDG', 'TDY', 'ITW', 'EMR', 'ETN',
            
            # Real Estate & REITs
            'AMT', 'PLD', 'CCI', 'EQIX', 'PSA', 'EXR', 'AVB', 'EQR', 'MAA',
            'UDR', 'ESS', 'CPT', 'AIV', 'BXP', 'VTR', 'PEAK',
            
            # Popular Meme Stocks & SPACs
            'GME', 'AMC', 'BB', 'NOK', 'CLOV', 'WISH', 'SPCE', 'PLTR', 'SOFI',
            'RKT', 'UWMC', 'CLNE', 'WKHS', 'NKLA', 'HYLN', 'XL', 'QS',
            
            # Crypto-related
            'COIN', 'MSTR', 'RIOT', 'MARA', 'HUT', 'BITF', 'ARBKF',
            
            # ETFs & Indices
            'SPY', 'QQQ', 'IWM', 'VTI', 'VOO', 'VEA', 'VWO', 'BND', 'TLT',
            'GLD', 'SLV', 'USO', 'UNG', 'TQQQ', 'SQQQ', 'UPRO', 'SPXU',
            
            # International
            'ASML', 'TSM', 'SAP', 'NVO', 'UL', 'RHHBY', 'TM', 'HMC', 'SONY',
            'NTES', 'BIDU', 'TME', 'VIPS', 'YMM', 'WB', 'DIDI', 'GRAB',
            
            # Emerging & Growth
            'ROKU', 'ZM', 'DOCU', 'SNOW', 'PLTR', 'CRWD', 'OKTA', 'DDOG',
            'ESTC', 'MDB', 'WDAY', 'SHOP', 'TWLO', 'PINS', 'SNAP', 'SPOT', 
            'SQ', 'UBER', 'LYFT', 'ABNB', 'DASH',
            
            # Penny Stocks (popular ones)
            'SNDL', 'NAKD', 'CTRM', 'TOPS', 'SHIP', 'GNUS', 'HTBX', 'BIOL',
            'ATOS', 'OCGN', 'ZOM', 'TNXP'
        }
    
    def _load_common_words_blacklist(self) -> Set[str]:
        """Load a blacklist of common English words that are not stock symbols."""
        return {
            # Common 1-2 letter words
            'A', 'AN', 'AS', 'AT', 'BE', 'BY', 'DO', 'GO', 'HE', 'IF', 'IN', 'IS', 'IT', 'ME', 'MY', 'NO', 'OF', 'ON', 'OR', 'SO', 'TO', 'UP', 'US', 'WE',
            
            # Common 3 letter words
            'ALL', 'AND', 'ANY', 'ARE', 'BUT', 'CAN', 'DID', 'END', 'FOR', 'GET', 'HAD', 'HAS', 'HER', 'HIM', 'HIS', 'HOW', 'ITS', 'LET', 'MAN', 'NEW', 'NOT', 'NOW', 'OLD', 'ONE', 'OUR', 'OUT', 'PUT', 'SAY', 'SEE', 'SHE', 'THE', 'TOO', 'TRY', 'TWO', 'USE', 'WAS', 'WAY', 'WHO', 'WHY', 'YES', 'YOU',
            
            # Common 4 letter words
            'ABLE', 'ALSO', 'AWAY', 'BACK', 'BEST', 'BOTH', 'CALL', 'CAME', 'CARE', 'CASE', 'COME', 'COST', 'DAYS', 'DEAD', 'DEAL', 'DEEP', 'DOES', 'DONE', 'DOWN', 'DRAW', 'DROP', 'EACH', 'EASY', 'EVEN', 'EVER', 'FACE', 'FACT', 'FAIR', 'FALL', 'FAR', 'FAST', 'FEEL', 'FEET', 'FELT', 'FILL', 'FIND', 'FINE', 'FIRE', 'FIVE', 'FLAT', 'FLOW', 'FOLD', 'FOOD', 'FOOT', 'FOUR', 'FREE', 'FROM', 'FULL', 'GAIN', 'GAME', 'GAVE', 'GIVE', 'GOAL', 'GOES', 'GOOD', 'GOT', 'GREW', 'GUN', 'HAND', 'HARD', 'HEAD', 'HEAR', 'HEAT', 'HELD', 'HELP', 'HERE', 'HIGH', 'HILL', 'HOLD', 'HOLE', 'HOME', 'HOPE', 'HOST', 'HOUR', 'HUGE', 'HURT', 'IDEA', 'INTO', 'ITEM', 'JUST', 'KEEP', 'KEPT', 'KILL', 'KIND', 'KNEW', 'KNOW', 'LACK', 'LADY', 'LAND', 'LARGE', 'LAST', 'LATE', 'LAW', 'LAZY', 'LEAD', 'LEFT', 'LESS', 'LIFE', 'LIFT', 'LIKE', 'LINE', 'LINK', 'LIST', 'LIVE', 'LOAD', 'LOCK', 'LONG', 'LOOK', 'LOSE', 'LOSS', 'LOST', 'LOTS', 'LOUD', 'LOVE', 'LUCK', 'MADE', 'MAIN', 'MAKE', 'MALE', 'MANY', 'MASS', 'MEAN', 'MEET', 'MELT', 'MERE', 'MESH', 'MICE', 'MILD', 'MIND', 'MINE', 'MINT', 'MISS', 'MIST', 'MIX', 'MODE', 'MOLD', 'MOST', 'MOVE', 'MUCH', 'MUST', 'NAME', 'NEAR', 'NECK', 'NEED', 'NEST', 'NEWS', 'NEXT', 'NICE', 'NINE', 'NODE', 'NONE', 'NOSE', 'NOTE', 'NOUN', 'NUTS', 'OBEY', 'ODDS', 'OIL', 'ONLY', 'ONTO', 'OPEN', 'ORAL', 'OVER', 'OWES', 'OWNS', 'PACE', 'PACK', 'PAGE', 'PAID', 'PAIN', 'PAIR', 'PALE', 'PALM', 'PARK', 'PART', 'PASS', 'PAST', 'PATH', 'PEAK', 'PICK', 'PILE', 'PILL', 'PINE', 'PINK', 'PIPE', 'PLAN', 'PLAY', 'PLOT', 'PLUG', 'PLUS', 'POEM', 'POET', 'POLE', 'POLL', 'POOL', 'POOR', 'PORT', 'POSE', 'POST', 'POUR', 'PRAY', 'PULL', 'PUMP', 'PURE', 'PUSH', 'PUTS', 'QUIT', 'RACE', 'RAIL', 'RAIN', 'RANK', 'RARE', 'RATE', 'RAYS', 'READ', 'REAL', 'REAR', 'RELY', 'RENT', 'REST', 'RICE', 'RICH', 'RIDE', 'RING', 'RISE', 'RISK', 'ROAD', 'ROAR', 'ROCK', 'RODE', 'ROLE', 'ROLL', 'ROOF', 'ROOM', 'ROOT', 'ROPE', 'ROSE', 'RUDE', 'RULE', 'RUSH', 'RUST', 'SAFE', 'SAID', 'SAIL', 'SAKE', 'SALE', 'SALT', 'SAME', 'SAND', 'SAVE', 'SAYS', 'SCAN', 'SEAT', 'SEED', 'SEEK', 'SEEM', 'SEEN', 'SELL', 'SEND', 'SENT', 'SETS', 'SEWN', 'SHED', 'SHIP', 'SHOE', 'SHOP', 'SHOT', 'SHOW', 'SHUT', 'SICK', 'SIDE', 'SIGN', 'SILK', 'SING', 'SINK', 'SIZE', 'SKIN', 'SKIP', 'SLAM', 'SLAP', 'SLID', 'SLIM', 'SLIP', 'SLOW', 'SNAP', 'SNOW', 'SOAP', 'SOFT', 'SOIL', 'SOLD', 'SOLE', 'SOME', 'SONG', 'SOON', 'SORE', 'SORT', 'SOUL', 'SOUP', 'SOUR', 'SPAN', 'SPIN', 'SPIT', 'SPOT', 'SPUN', 'STAR', 'STAY', 'STEM', 'STEP', 'STIR', 'STOP', 'SUCH', 'SUIT', 'SURE', 'SWIM', 'TAIL', 'TAKE', 'TALE', 'TALK', 'TALL', 'TANK', 'TAPE', 'TASK', 'TEAM', 'TEAR', 'TELL', 'TEND', 'TENT', 'TERM', 'TEST', 'TEXT', 'THAN', 'THAT', 'THEM', 'THEN', 'THEY', 'THIN', 'THIS', 'THUS', 'TICK', 'TIDE', 'TIDY', 'TIE', 'TILL', 'TIME', 'TINY', 'TIRE', 'TOLD', 'TONE', 'TOOK', 'TOOL', 'TOPS', 'TORN', 'TOSS', 'TOUR', 'TOWN', 'TOYS', 'TREE', 'TRIM', 'TRIP', 'TRUE', 'TUBE', 'TUNE', 'TURN', 'TWIN', 'TYPE', 'UGLY', 'UNIT', 'UPON', 'USED', 'USER', 'USES', 'VAST', 'VERY', 'VIEW', 'VINE', 'VISE', 'VOID', 'VOTE', 'WAGE', 'WAIT', 'WAKE', 'WALK', 'WALL', 'WANT', 'WARD', 'WARM', 'WARN', 'WASH', 'WAVE', 'WAYS', 'WEAK', 'WEAR', 'WEED', 'WEEK', 'WELL', 'WENT', 'WERE', 'WEST', 'WHAT', 'WHEN', 'WHEY', 'WHIP', 'WHOM', 'WIDE', 'WIFE', 'WILD', 'WILL', 'WIND', 'WINE', 'WING', 'WIRE', 'WISE', 'WISH', 'WITH', 'WOLF', 'WOMB', 'WON', 'WOOD', 'WOOL', 'WORD', 'WORE', 'WORK', 'WORM', 'WORN', 'WRAP', 'YARD', 'YARN', 'YEAR', 'YELL', 'YET', 'YOKE', 'YOUR', 'ZERO', 'ZONE',
            
            # Common 5 letter words
            'ABOUT', 'ABOVE', 'ABUSE', 'ACTOR', 'ACUTE', 'ADMIT', 'ADOPT', 'ADULT', 'AFTER', 'AGAIN', 'AGENT', 'AGREE', 'AHEAD', 'ALARM', 'ALBUM', 'ALERT', 'ALIEN', 'ALIGN', 'ALIKE', 'ALIVE', 'ALLOW', 'ALONE', 'ALONG', 'ALTER', 'AMONG', 'ANGER', 'ANGLE', 'ANGRY', 'APART', 'APPLE', 'APPLY', 'ARENA', 'ARGUE', 'ARISE', 'ARRAY', 'ASIDE', 'ASSET', 'AVOID', 'AWAKE', 'AWARD', 'AWARE', 'BADLY', 'BAKER', 'BASES', 'BASIC', 'BEACH', 'BEGAN', 'BEGIN', 'BEING', 'BELOW', 'BENCH', 'BILLY', 'BIRTH', 'BLACK', 'BLAME', 'BLANK', 'BLIND', 'BLOCK', 'BLOOD', 'BOARD', 'BOOST', 'BOOTH', 'BOUND', 'BRAIN', 'BRAND', 'BRASS', 'BRAVE', 'BREAD', 'BREAK', 'BREED', 'BRIEF', 'BRING', 'BROAD', 'BROKE', 'BROWN', 'BUILD', 'BUILT', 'BUYER', 'CABLE', 'CALIF', 'CARRY', 'CATCH', 'CAUSE', 'CHAIN', 'CHAIR', 'CHAOS', 'CHARM', 'CHART', 'CHASE', 'CHEAP', 'CHECK', 'CHEST', 'CHIEF', 'CHILD', 'CHINA', 'CHOSE', 'CIVIL', 'CLAIM', 'CLASS', 'CLEAN', 'CLEAR', 'CLICK', 'CLIMB', 'CLOCK', 'CLOSE', 'CLOUD', 'COACH', 'COAST', 'COULD', 'COUNT', 'COURT', 'COVER', 'CRAFT', 'CRASH', 'CRAZY', 'CREAM', 'CRIME', 'CROSS', 'CROWD', 'CROWN', 'CRUDE', 'CURVE', 'CYCLE', 'DAILY', 'DANCE', 'DATED', 'DEALT', 'DEATH', 'DEBUT', 'DELAY', 'DEPTH', 'DOING', 'DOUBT', 'DOZEN', 'DRAFT', 'DRAMA', 'DRANK', 'DRAWN', 'DREAM', 'DRESS', 'DRILL', 'DRINK', 'DRIVE', 'DROVE', 'DYING', 'EAGER', 'EARLY', 'EARTH', 'EIGHT', 'ELITE', 'EMPTY', 'ENEMY', 'ENJOY', 'ENTER', 'ENTRY', 'EQUAL', 'ERROR', 'EVENT', 'EVERY', 'EXACT', 'EXIST', 'EXTRA', 'FAITH', 'FALSE', 'FAULT', 'FIBER', 'FIELD', 'FIFTH', 'FIFTY', 'FIGHT', 'FINAL', 'FIRST', 'FIXED', 'FLASH', 'FLEET', 'FLOOR', 'FLUID', 'FOCUS', 'FORCE', 'FORTH', 'FORTY', 'FORUM', 'FOUND', 'FRAME', 'FRANK', 'FRAUD', 'FRESH', 'FRONT', 'FROST', 'FRUIT', 'FULLY', 'FUNNY', 'GIANT', 'GIVEN', 'GLASS', 'GLOBE', 'GOING', 'GRACE', 'GRADE', 'GRAND', 'GRANT', 'GRASS', 'GRAVE', 'GREAT', 'GREEN', 'GROSS', 'GROUP', 'GROWN', 'GUARD', 'GUESS', 'GUEST', 'GUIDE', 'HAPPY', 'HARRY', 'HEART', 'HEAVY', 'HORSE', 'HOTEL', 'HOUSE', 'HUMAN', 'IDEAL', 'IMAGE', 'INDEX', 'INNER', 'INPUT', 'ISSUE', 'JAPAN', 'JIMMY', 'JOINT', 'JONES', 'JUDGE', 'KNOWN', 'LABEL', 'LARGE', 'LASER', 'LATER', 'LAUGH', 'LAYER', 'LEARN', 'LEASE', 'LEAST', 'LEAVE', 'LEGAL', 'LEVEL', 'LEWIS', 'LIGHT', 'LIMIT', 'LINKS', 'LIVES', 'LOCAL', 'LOOSE', 'LOWER', 'LUCKY', 'LUNCH', 'LYING', 'MAGIC', 'MAJOR', 'MAKER', 'MARCH', 'MARIA', 'MATCH', 'MAYBE', 'MAYOR', 'MEANT', 'MEDIA', 'METAL', 'MIGHT', 'MINOR', 'MINUS', 'MIXED', 'MODEL', 'MONEY', 'MONTH', 'MORAL', 'MOTOR', 'MOUNT', 'MOUSE', 'MOUTH', 'MOVED', 'MOVIE', 'MUSIC', 'NEEDS', 'NEVER', 'NEWLY', 'NIGHT', 'NOISE', 'NORTH', 'NOTED', 'NOVEL', 'NURSE', 'OCCUR', 'OCEAN', 'OFFER', 'OFTEN', 'ORDER', 'OTHER', 'OUGHT', 'PAINT', 'PANEL', 'PAPER', 'PARTY', 'PEACE', 'PETER', 'PHASE', 'PHONE', 'PHOTO', 'PIANO', 'PIECE', 'PILOT', 'PITCH', 'PLACE', 'PLAIN', 'PLANE', 'PLANT', 'PLATE', 'PLAZA', 'PLOT', 'PLUG', 'PLUS', 'POINT', 'POUND', 'POWER', 'PRESS', 'PRICE', 'PRIDE', 'PRIME', 'PRINT', 'PRIOR', 'PRIZE', 'PROOF', 'PROUD', 'PROVE', 'QUEEN', 'QUICK', 'QUIET', 'QUITE', 'RADIO', 'RAISE', 'RANGE', 'RAPID', 'RATIO', 'REACH', 'READY', 'REALM', 'REBEL', 'REFER', 'RELAX', 'REPAY', 'REPLY', 'RIGHT', 'RIGID', 'RIVER', 'ROBIN', 'ROGER', 'ROMAN', 'ROUGH', 'ROUND', 'ROUTE', 'ROYAL', 'RURAL', 'SCALE', 'SCENE', 'SCOPE', 'SCORE', 'SENSE', 'SERVE', 'SETUP', 'SEVEN', 'SHALL', 'SHAPE', 'SHARE', 'SHARP', 'SHEET', 'SHELF', 'SHELL', 'SHIFT', 'SHINE', 'SHIRT', 'SHOCK', 'SHOOT', 'SHORT', 'SHOWN', 'SIDED', 'SIGHT', 'SILLY', 'SINCE', 'SIXTY', 'SIZED', 'SKILL', 'SLEEP', 'SLIDE', 'SMALL', 'SMART', 'SMILE', 'SMITH', 'SMOKE', 'SNAKE', 'SNOW', 'SOLAR', 'SOLID', 'SOLVE', 'SORRY', 'SOUND', 'SOUTH', 'SPACE', 'SPARE', 'SPEAK', 'SPEED', 'SPEND', 'SPENT', 'SPLIT', 'SPOKE', 'SPORT', 'STAFF', 'STAGE', 'STAKE', 'STAND', 'START', 'STATE', 'STEAM', 'STEEL', 'STEEP', 'STEER', 'STEPS', 'STICK', 'STILL', 'STOCK', 'STONE', 'STOOD', 'STORE', 'STORM', 'STORY', 'STRIP', 'STUCK', 'STUDY', 'STUFF', 'STYLE', 'SUGAR', 'SUITE', 'SUPER', 'SWEET', 'TABLE', 'TAKEN', 'TASTE', 'TAXES', 'TEACH', 'TEETH', 'TERRY', 'TEXAS', 'THANK', 'THEFT', 'THEIR', 'THEME', 'THERE', 'THESE', 'THICK', 'THING', 'THINK', 'THIRD', 'THOSE', 'THREE', 'THREW', 'THROW', 'THUMB', 'TIGHT', 'TIMER', 'TIMES', 'TIRED', 'TITLE', 'TODAY', 'TOKEN', 'TOPIC', 'TOTAL', 'TOUCH', 'TOUGH', 'TOWER', 'TRACK', 'TRADE', 'TRAIN', 'TREAT', 'TREND', 'TRIAL', 'TRIBE', 'TRICK', 'TRIED', 'TRIES', 'TRULY', 'TRUNK', 'TRUST', 'TRUTH', 'TWICE', 'TWIST', 'TYLER', 'TYPES', 'UNCLE', 'UNDER', 'UNDUE', 'UNION', 'UNITY', 'UNTIL', 'UPPER', 'UPSET', 'URBAN', 'USAGE', 'USUAL', 'VALID', 'VALUE', 'VIDEO', 'VIRUS', 'VISIT', 'VITAL', 'VOCAL', 'VOICE', 'WASTE', 'WATCH', 'WATER', 'WAVES', 'WAYS', 'WEIRD', 'WELSH', 'WHEEL', 'WHERE', 'WHICH', 'WHILE', 'WHITE', 'WHOLE', 'WHOSE', 'WOMAN', 'WOMEN', 'WORLD', 'WORRY', 'WORSE', 'WORST', 'WORTH', 'WOULD', 'WRITE', 'WRONG', 'WROTE', 'YOUNG', 'YOUTH'
        }
    
    def extract_stock_symbols_from_text(self, text: str) -> List[str]:
        """Extract stock symbols from text using multiple patterns with improved filtering."""
        symbols = set()
        
        # Pattern 1: $SYMBOL format (e.g., $AAPL, $TSLA) - High confidence
        dollar_pattern = r'\$([A-Z]{1,5})\b'
        dollar_matches = re.findall(dollar_pattern, text.upper())
        for match in dollar_matches:
            if match in self.stock_symbols and match not in self.blacklisted_words:
                symbols.add(match)
        
        # Pattern 2: High-confidence financial phrases (handle punctuation)
        high_confidence_phrases = [
            r'\b([A-Z]{1,5})\s+stock\b',
            r'\bshares?\s+of\s+([A-Z]{1,5})\b',
            r'\bbuying\s+([A-Z]{1,5})\b',
            r'\bselling\s+([A-Z]{1,5})\b',
            r'\bholding\s+([A-Z]{1,5})\b',
            r'\b([A-Z]{1,5})\s+shares?\b',
            r'\b([A-Z]{1,5})\s+to\s+the\s+moon\b',
            r'\b([A-Z]{1,5})\s+diamond\s+hands\b',
            r'\b([A-Z]{1,5})\s+call\s+options?\b',
            r'\b([A-Z]{1,5})\s+put\s+options?\b',
            r'\b([A-Z]{1,5})\s+earnings?\b',
            r'\b([A-Z]{1,5})\s+dividend\b',
            r'\b([A-Z]{1,5})\s+price\b',
            r'\b([A-Z]{1,5})\s+chart\b',
            r'\b([A-Z]{1,5})\s+analysis\b',
            r'\b([A-Z]{1,5})\s+DD\b',  # Due Diligence
            r'\b([A-Z]{1,5})\s+position\b',
            r'\b([A-Z]{1,5})\s+portfolio\b',
            r'\b([A-Z]{1,5})\s+investment\b',
            r'\b([A-Z]{1,5})\s+valuation\b',
            r'\b([A-Z]{1,5})\s+market\s+cap\b',
            r'\b([A-Z]{1,5})\s+PE\s+ratio\b',
            r'\b([A-Z]{1,5})\s+revenue\b',
            r'\b([A-Z]{1,5})\s+profit\b',
            r'\b([A-Z]{1,5})\s+loss\b',
            r'\b([A-Z]{1,5})\s+breakout\b',
            r'\b([A-Z]{1,5})\s+resistance\b',
            r'\b([A-Z]{1,5})\s+support\b',
            r'\b([A-Z]{1,5})\s+bullish\b',
            r'\b([A-Z]{1,5})\s+bearish\b',
            r'\b([A-Z]{1,5})\s+long\b',
            r'\b([A-Z]{1,5})\s+short\b',
            r'\b([A-Z]{1,5})\s+YOLO\b',
            r'\b([A-Z]{1,5})\s+squeeze\b',
            r'\b([A-Z]{1,5})\s+rocket\b',
            r'\b([A-Z]{1,5})\s+moon\b',
            r'\b([A-Z]{1,5})\s+dip\b',
            r'\b([A-Z]{1,5})\s+crash\b',
            r'\b([A-Z]{1,5})\s+pump\b',
            r'\b([A-Z]{1,5})\s+dump\b',
            # Handle punctuation and emojis
            r'\b([A-Z]{1,5})\s+🚀\b',
            r'\b([A-Z]{1,5})\s+📈\b',
            r'\b([A-Z]{1,5})\s+📉\b',
            # More flexible patterns with punctuation
            r'\b([A-Z]{1,5})\s+diamond\s+hands[,!.]?\b',
            r'\b([A-Z]{1,5})\s+to\s+the\s+moon[,!.]?\b',
            r'\b([A-Z]{1,5})\s+earnings?[,!.]?\b',
            r'\b([A-Z]{1,5})\s+stock[,!.]?\b',
            r'\b([A-Z]{1,5})\s+shares?[,!.]?\b',
            r'\b([A-Z]{1,5})\s+position[,!.]?\b',
            r'\b([A-Z]{1,5})\s+price[,!.]?\b',
            r'\b([A-Z]{1,5})\s+chart[,!.]?\b',
            r'\b([A-Z]{1,5})\s+analysis[,!.]?\b',
            r'\b([A-Z]{1,5})\s+dividend[,!.]?\b',
            r'\b([A-Z]{1,5})\s+squeeze[,!.]?\b',
            r'\b([A-Z]{1,5})\s+rocket[,!.]?\b',
            r'\b([A-Z]{1,5})\s+moon[,!.]?\b',
            r'\b([A-Z]{1,5})\s+dip[,!.]?\b',
            r'\b([A-Z]{1,5})\s+crash[,!.]?\b',
            r'\b([A-Z]{1,5})\s+pump[,!.]?\b',
            r'\b([A-Z]{1,5})\s+dump[,!.]?\b'
        ]
        
        for phrase in high_confidence_phrases:
            matches = re.findall(phrase, text.upper())
            for match in matches:
                if match in self.stock_symbols and match not in self.blacklisted_words:
                    symbols.add(match)
        
        # Pattern 3: Medium confidence - require multiple indicators
        medium_confidence_patterns = [
            r'\b([A-Z]{1,5})\s+is\s+(?:going|gonna|will)\s+(?:up|down|to\s+the\s+moon|to\s+zero)\b',
            r'\b(?:think|believe|expect)\s+([A-Z]{1,5})\s+(?:will|is|to)\b',
            r'\b([A-Z]{1,5})\s+(?:looks|seems)\s+(?:good|bad|promising|risky)\b',
            r'\b(?:bullish|bearish)\s+on\s+([A-Z]{1,5})\b',
            r'\b([A-Z]{1,5})\s+(?:squeeze|moon|rocket|dip|crash|pump|dump)\b'
        ]
        
        for pattern in medium_confidence_patterns:
            matches = re.findall(pattern, text.upper())
            for match in matches:
                if match in self.stock_symbols and match not in self.blacklisted_words:
                    # Only add if it's a longer symbol (3+ chars) or very specific stock
                    if len(match) >= 3 or match in {'GME', 'AMC', 'BB', 'NOK', 'SPY', 'QQQ', 'VTI', 'VOO'}:
                        symbols.add(match)
        
        # Pattern 4: Simple word boundary detection for known stock symbols
        words = re.findall(r'\b[A-Z]{1,5}\b', text.upper())
        for word in words:
            if word in self.stock_symbols and word not in self.blacklisted_words:
                symbols.add(word)
        
        return list(symbols)
    
    def extract_stock_symbols_from_posts(self, posts: List[RedditPost]) -> Dict[str, List[RedditPost]]:
        """Extract stock symbols from a list of posts and group posts by symbol."""
        symbol_posts = {}
        
        for post in posts:
            # Combine title and content for analysis
            full_text = f"{post.title}\n\n{post.content}"
            
            # Extract symbols from this post
            symbols = self.extract_stock_symbols_from_text(full_text)
            
            # Group posts by symbol
            for symbol in symbols:
                if symbol not in symbol_posts:
                    symbol_posts[symbol] = []
                symbol_posts[symbol].append(post)
        
        return symbol_posts
    
    def get_top_stocks_from_posts(self, posts: List[RedditPost], min_mentions: int = 0) -> List[tuple]:
        """Get stocks from posts with wealth allocation based on mention counts."""
        symbol_posts = self.extract_stock_symbols_from_posts(posts)
        
        # Calculate mention counts and wealth allocation (0.5% per mention)
        stock_mentions = []
        for symbol, symbol_posts_list in symbol_posts.items():
            mention_count = len(symbol_posts_list)
            if mention_count >= min_mentions:
                # Calculate total engagement (score + comments)
                total_engagement = sum(post.score + post.num_comments for post in symbol_posts_list)
                # Calculate wealth allocation: 0.5% per mention
                wealth_allocation = mention_count * 0.5
                stock_mentions.append((symbol, mention_count, total_engagement, wealth_allocation))
        
        # Sort by mention count, then by engagement
        stock_mentions.sort(key=lambda x: (x[1], x[2]), reverse=True)
        
        return stock_mentions
    
    def get_top_posts(self, subreddit_name: str, limit: int = 100, time_filter: str = 'day') -> List[RedditPost]:
        """Get top posts from a specific subreddit."""
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            posts = []
            
            print(f"Scraping top {limit} posts from r/{subreddit_name}...")
            
            for submission in subreddit.top(time_filter=time_filter, limit=limit):
                # Skip stickied posts and ads
                if submission.stickied or submission.is_self is False:
                    continue
                
                post = RedditPost(
                    title=submission.title,
                    content=submission.selftext if submission.selftext else "",
                    author=str(submission.author) if submission.author else "[deleted]",
                    score=submission.score,
                    num_comments=submission.num_comments,
                    created_utc=datetime.fromtimestamp(submission.created_utc),
                    url=f"https://reddit.com{submission.permalink}",
                    subreddit=subreddit_name,
                    post_id=submission.id
                )
                posts.append(post)
                
                # Rate limiting
                time.sleep(0.1)
            
            print(f"Successfully scraped {len(posts)} posts from r/{subreddit_name}")
            return posts
            
        except Exception as e:
            print(f"Error scraping r/{subreddit_name}: {e}")
            return []
    
    def get_hot_posts(self, subreddit_name: str, limit: int = 50) -> List[RedditPost]:
        """Get hot posts from a specific subreddit."""
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            posts = []
            
            print(f"Scraping hot {limit} posts from r/{subreddit_name}...")
            
            for submission in subreddit.hot(limit=limit):
                # Skip stickied posts and ads
                if submission.stickied or submission.is_self is False:
                    continue
                
                post = RedditPost(
                    title=submission.title,
                    content=submission.selftext if submission.selftext else "",
                    author=str(submission.author) if submission.author else "[deleted]",
                    score=submission.score,
                    num_comments=submission.num_comments,
                    created_utc=datetime.fromtimestamp(submission.created_utc),
                    url=f"https://reddit.com{submission.permalink}",
                    subreddit=subreddit_name,
                    post_id=submission.id
                )
                posts.append(post)
                
                # Rate limiting
                time.sleep(0.1)
            
            print(f"Successfully scraped {len(posts)} posts from r/{subreddit_name}")
            return posts
            
        except Exception as e:
            print(f"Error scraping r/{subreddit_name}: {e}")
            return []
    
    def get_posts_by_keywords(self, subreddit_name: str, keywords: List[str], limit: int = 50) -> List[RedditPost]:
        """Search for posts containing specific keywords."""
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            posts = []
            
            for keyword in keywords:
                print(f"Searching for '{keyword}' in r/{subreddit_name}...")
                
                for submission in subreddit.search(keyword, limit=limit//len(keywords)):
                    # Skip stickied posts and ads
                    if submission.stickied or submission.is_self is False:
                        continue
                    
                    post = RedditPost(
                        title=submission.title,
                        content=submission.selftext if submission.selftext else "",
                        author=str(submission.author) if submission.author else "[deleted]",
                        score=submission.score,
                        num_comments=submission.num_comments,
                        created_utc=datetime.fromtimestamp(submission.created_utc),
                        url=f"https://reddit.com{submission.permalink}",
                        subreddit=subreddit_name,
                        post_id=submission.id
                    )
                    posts.append(post)
                    
                    # Rate limiting
                    time.sleep(0.1)
            
            print(f"Found {len(posts)} posts containing keywords in r/{subreddit_name}")
            return posts
            
        except Exception as e:
            print(f"Error searching r/{subreddit_name}: {e}")
            return []
    
    def scrape_multiple_subreddits(self, subreddits: List[str] = None, limit_per_sub: int = 20) -> List[RedditPost]:
        """Scrape posts from multiple subreddits."""
        if subreddits is None:
            subreddits = self.financial_subreddits
        
        all_posts = []
        
        for subreddit in subreddits:
            posts = self.get_hot_posts(subreddit, limit_per_sub)
            all_posts.extend(posts)
            time.sleep(1)  # Be respectful to Reddit's API
        
        return all_posts
    
    def filter_recent_posts(self, posts: List[RedditPost], hours: int = 24) -> List[RedditPost]:
        """Filter posts to only include recent ones."""
        cutoff_time = datetime.now() - timedelta(hours=hours)
        return [post for post in posts if post.created_utc >= cutoff_time]
    
    def filter_high_engagement_posts(self, posts: List[RedditPost], min_score: int = 10, min_comments: int = 5) -> List[RedditPost]:
        """Filter posts based on engagement metrics."""
        return [post for post in posts if post.score >= min_score and post.num_comments >= min_comments]
    
    def format_posts_for_analysis(self, posts: List[RedditPost]) -> List[Dict]:
        """Format Reddit posts for sentiment analysis."""
        formatted_posts = []
        
        for post in posts:
            # Combine title and content for analysis
            full_text = f"{post.title}\n\n{post.content}".strip()
            
            formatted_post = {
                'id': post.post_id,
                'text': full_text,
                'source': f"Reddit r/{post.subreddit}",
                'author': post.author,
                'score': post.score,
                'comments': post.num_comments,
                'created': post.created_utc.isoformat(),
                'url': post.url,
                'subreddit': post.subreddit
            }
            formatted_posts.append(formatted_post)
        
        return formatted_posts

def main():
    """Demo function to test Reddit scraping."""
    try:
        # Check if Reddit credentials are set
        if not os.getenv('REDDIT_CLIENT_ID'):
            print("Reddit API credentials not found!")
            print("Please set the following environment variables:")
            print("- REDDIT_CLIENT_ID")
            print("- REDDIT_CLIENT_SECRET")
            print("- REDDIT_USER_AGENT (optional)")
            print("\nTo get these credentials:")
            print("1. Go to https://www.reddit.com/prefs/apps")
            print("2. Click 'Create App' or 'Create Another App'")
            print("3. Choose 'script' as the app type")
            print("4. Add your credentials to .env file")
            return
        
        # Initialize scraper
        scraper = RedditScraper()
        
        # Scrape WallStreetBets top posts
        print("=== Reddit Scraper Demo ===\n")
        
        # Get top posts from WallStreetBets
        wsb_posts = scraper.get_top_posts('wallstreetbets', limit=20, time_filter='day')
        
        if wsb_posts:
            print(f"\nFound {len(wsb_posts)} posts from r/wallstreetbets")
            
            # Show first few posts
            for i, post in enumerate(wsb_posts[:3], 1):
                print(f"\n--- Post {i} ---")
                print(f"Title: {post.title}")
                print(f"Score: {post.score} | Comments: {post.num_comments}")
                print(f"Author: {post.author}")
                print(f"Created: {post.created_utc}")
                print(f"Content: {post.content[:200]}...")
                print(f"URL: {post.url}")
            
            # Format for analysis
            formatted_posts = scraper.format_posts_for_analysis(wsb_posts)
            print(f"\nFormatted {len(formatted_posts)} posts for sentiment analysis")
            
        else:
            print("No posts found. Check your Reddit API credentials.")
            
    except Exception as e:
        print(f"Error in Reddit scraper demo: {e}")

if __name__ == "__main__":
    main()
