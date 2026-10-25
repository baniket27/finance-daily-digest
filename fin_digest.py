#!/usr/bin/env python3
import sys
import os
import subprocess
from pathlib import Path

# Add project root to path
PROJECT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_DIR))

from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, OUTPUT_DIR
from news_aggregator import get_daily_finance_news
from concept_engine import get_daily_concepts
from pdf_generator import build_daily_pdf
from telegram_dispatcher import send_pdf_to_telegram, test_telegram_connection

def generate_edition(save_images=True):
    print("==================================================")
    print("    THE DAILY CAPITAL DISPATCH & MASTERCLASS      ")
    print("==================================================")
    news = get_daily_finance_news()
    concepts = get_daily_concepts()
    
    pdf_path = build_daily_pdf(news, concepts)
    print(f"Generated 2-page PDF: {pdf_path}")
    
    if save_images:
        try:
            import fitz
            doc = fitz.open(pdf_path)
            for i, page in enumerate(doc):
                pix = page.get_pixmap(dpi=150)
                img_path = OUTPUT_DIR / f"page_{i+1}.png"
                pix.save(str(img_path))
            print(f"Rendered preview images: {OUTPUT_DIR}/page_1.png and page_2.png")
        except Exception as e:
            pass

    return pdf_path, news, concepts

def cmd_preview():
    pdf_path, news, concepts = generate_edition()
    print(f"\nOpening {pdf_path} in your default PDF viewer...")
    try:
        subprocess.run(["open", pdf_path], check=True)
    except Exception as e:
        print(f"Could not open automatically: {e}")
    return pdf_path

def cmd_send():
    pdf_path, news, concepts = generate_edition()
    
    # Compose an executive summary caption for Telegram
    date_str = news.get("date", "")
    caption_lines = [
        f"🏛 *The Daily Capital Dispatch* • {date_str}",
        "",
        "📰 *PAGE 1: TOP FINANCE SIGNALS*",
    ]
    
    if news.get("economic_times"):
        caption_lines.append(f"• *ET:* {news['economic_times'][0]['title']}")
    if news.get("google_finance"):
        caption_lines.append(f"• *GF:* {news['google_finance'][0]['title']}")
    if news.get("yahoo_finance"):
        caption_lines.append(f"• *YF:* {news['yahoo_finance'][0]['title']}")
        
    caption_lines.append("")
    caption_lines.append("🎓 *PAGE 2: 4 DEEP CONCEPTS*")
    for idx, c in enumerate(concepts[:4], 1):
        caption_lines.append(f"• {idx}. *{c['title']}* ({c['pillar']})")
        
    caption_lines.append("")
    caption_lines.append("📎 *Full 2-Page Executive PDF attached above.*")
    caption = "\n".join(caption_lines)

    success = send_pdf_to_telegram(pdf_path, caption=caption)
    if success:
        print("\nDaily finance dispatch delivered to Telegram successfully!")
    else:
        print("\nDelivery failed or credentials not configured.")
        print("Run: python fin_digest.py setup-telegram")

def cmd_test_telegram():
    print("Testing Telegram connection...")
    result = test_telegram_connection()
    if result.get("success"):
        print(f"SUCCESS! Connected to Telegram Bot: @{result['bot_username']}")
        print(f"Test message sent to Chat ID: {result['chat_id']}")
    else:
        print(f"FAILED: {result.get('error')}")

def cmd_setup_telegram():
    print("==================================================")
    print("        TELEGRAM BOT CONFIGURATION WIZARD         ")
    print("==================================================")
    print("1. Open Telegram, search for @BotFather and send /newbot")
    print("2. Enter a bot name and bot username to get your HTTP API Token.")
    print("3. Start your bot in Telegram, then check @userinfobot for your Chat ID.\n")
    
    token = input("Enter Telegram Bot Token: ").strip()
    chat_id = input("Enter Telegram Chat ID: ").strip()

    if not token or not chat_id:
        print("Error: Both Token and Chat ID are required.")
        return

    env_path = PROJECT_DIR / ".env"
    with open(env_path, "w") as f:
        f.write(f"TELEGRAM_BOT_TOKEN={token}\n")
        f.write(f"TELEGRAM_CHAT_ID={chat_id}\n")
        f.write("GEMINI_API_KEY=\n")

    print(f"Saved configuration to {env_path}")
    print("Testing connection...")
    os.environ["TELEGRAM_BOT_TOKEN"] = token
    os.environ["TELEGRAM_CHAT_ID"] = chat_id
    cmd_test_telegram()

def cmd_cron_setup():
    python_bin = PROJECT_DIR / "venv" / "bin" / "python3"
    script_path = PROJECT_DIR / "fin_digest.py"
    log_path = OUTPUT_DIR / "cron.log"
    
    cron_entry = f"0 8 * * * cd {PROJECT_DIR} && {python_bin} {script_path} send >> {log_path} 2>&1"
    
    print("==================================================")
    print("           AUTOMATED DAILY SCHEDULE (CRON)        ")
    print("==================================================")
    print("To receive your 2-page PDF every morning at 8:00 AM:")
    print("\n1. Open your terminal crontab editor:")
    print("   crontab -e")
    print("\n2. Paste this exact line:")
    print(f"   {cron_entry}")
    print("\n3. Save and exit (in vim, press ESC then :wq and Enter).")
    print(f"\nExecution logs will be saved to: {log_path}")

def print_help():
    print("""
The Daily Capital Dispatch — 2-Page Finance Digest & Masterclass

Usage:
  python fin_digest.py preview         Fetch live news, generate PDF & open in macOS Preview
  python fin_digest.py generate        Generate today's 2-page PDF in output/
  python fin_digest.py send            Generate today's PDF & send to Telegram
  python fin_digest.py test-telegram   Verify Telegram Bot token & Chat ID
  python fin_digest.py setup-telegram  Interactive prompt to set Telegram credentials
  python fin_digest.py cron-setup      Print / configure daily 8:00 AM automation
""")

def main():
    if len(sys.argv) < 2:
        cmd_preview()
        return

    subcmd = sys.argv[1].lower()
    if subcmd == "preview":
        cmd_preview()
    elif subcmd == "generate":
        generate_edition()
    elif subcmd == "send":
        cmd_send()
    elif subcmd == "test-telegram":
        cmd_test_telegram()
    elif subcmd == "setup-telegram":
        cmd_setup_telegram()
    elif subcmd == "cron-setup":
        cmd_cron_setup()
    else:
        print_help()

if __name__ == "__main__":
    main()
