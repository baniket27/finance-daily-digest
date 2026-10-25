import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# Output directory for generated PDFs
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# Telegram Bot Settings
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "").strip()

# Gemini API Key (optional for AI concept augmentation)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()

# High-Yield Finance RSS Feeds
FEEDS = {
    # The Economic Times: Stocks, Economy & Corporate Markets
    "economic_times": [
        "https://economictimes.indiatimes.com/markets/stocks/rssfeeds/2146842.cms",
        "https://economictimes.indiatimes.com/news/economy/rssfeeds/1373380680.cms",
        "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms"
    ],
    # Google Finance: Global Macro, Central Banks, Treasury & Institutional
    "google_finance": [
        "https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=en&gl=US&ceid=US:en",
        "https://news.google.com/rss/search?q=central+bank+OR+treasury+OR+wall+street+OR+inflation&hl=en-US&gl=US&ceid=US:en"
    ],
    # Yahoo Finance: Equities, Capital Markets & Corporate Disclosures
    "yahoo_finance": [
        "https://news.google.com/rss/search?q=site:finance.yahoo.com+stock+OR+market+OR+fed&hl=en-US&gl=US&ceid=US:en",
        "https://finance.yahoo.com/rss/headline?s=^GSPC,^DJI,^IXIC,AAPL,MSFT,NVDA"
    ]
}

# PDF Palette & Styling (Executive Financial Publication)
COLORS = {
    "primary": "#0A192F",       # Deep Navy
    "secondary": "#1E3A8A",     # Cobalt / Royal Blue
    "accent": "#0D9488",        # Emerald / Teal
    "gold": "#D97706",          # Warm Gold
    "text_dark": "#0F172A",     # Near Black
    "text_muted": "#475569",    # Slate Muted
    "border": "#CBD5E1",        # Light Gray Border
    "bg_card": "#F8FAFC",       # Crisp Off-White Card
    "tag_et": "#991B1B",        # Crimson for Economic Times
    "tag_gf": "#1D4ED8",        # Google Blue for Google Finance
    "tag_yf": "#6D28D9",        # Yahoo Purple for Yahoo Finance
}
