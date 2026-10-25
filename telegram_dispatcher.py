import os
import requests
from pathlib import Path
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

def test_telegram_connection() -> dict:
    """Tests if the Telegram Bot Token and Chat ID are valid."""
    token = TELEGRAM_BOT_TOKEN
    chat_id = TELEGRAM_CHAT_ID

    if not token or not chat_id:
        return {
            "success": False,
            "error": "Missing credentials. Please set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID in .env"
        }

    # 1. Test getMe
    try:
        url_me = f"https://api.telegram.org/bot{token}/getMe"
        resp_me = requests.get(url_me, timeout=10)
        data_me = resp_me.json()
        if not data_me.get("ok"):
            return {
                "success": False,
                "error": f"Bot token invalid: {data_me.get('description')}"
            }
        bot_username = data_me["result"]["username"]
    except Exception as e:
        return {"success": False, "error": f"Network error contacting Telegram: {e}"}

    # 2. Test sending a test ping to chat_id
    try:
        url_msg = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": f"Connected to @{bot_username}!\nYour Daily Finance Digest Telegram provider is successfully linked.",
            "parse_mode": "Markdown"
        }
        resp_msg = requests.post(url_msg, json=payload, timeout=10)
        data_msg = resp_msg.json()
        if not data_msg.get("ok"):
            return {
                "success": False,
                "error": f"Failed to message chat_id {chat_id}: {data_msg.get('description')}"
            }
        return {
            "success": True,
            "bot_username": bot_username,
            "chat_id": chat_id
        }
    except Exception as e:
        return {"success": False, "error": f"Network error sending message: {e}"}

def send_pdf_to_telegram(pdf_path: str, caption: str = None) -> bool:
    """Uploads and sends the generated PDF document to the user's Telegram."""
    token = TELEGRAM_BOT_TOKEN
    chat_id = TELEGRAM_CHAT_ID

    if not token or not chat_id:
        print("\n" + "=" * 60)
        print("TELEGRAM CREDENTIALS NOT CONFIGURED YET")
        print("To receive daily PDFs on Telegram:")
        print("1. Message @BotFather on Telegram -> /newbot -> get HTTP API Token")
        print("2. Message @userinfobot on Telegram -> get your Chat ID")
        print("3. Put them into .env:")
        print("   TELEGRAM_BOT_TOKEN=123456789:ABCdefGhIJKlmNoPQRsTUVwxyZ")
        print("   TELEGRAM_CHAT_ID=987654321")
        print("=" * 60 + "\n")
        return False

    pdf_file = Path(pdf_path)
    if not pdf_file.exists():
        print(f"Error: PDF file {pdf_path} not found.")
        return False

    if not caption:
        caption = "📰 *Daily Finance Intelligence & Masterclass*\nPage 1: Top News • Page 2: 4 Deep Concepts"

    print(f"Dispatching {pdf_file.name} to Telegram chat {chat_id}...")
    url = f"https://api.telegram.org/bot{token}/sendDocument"

    try:
        with open(pdf_file, "rb") as f:
            files = {"document": (pdf_file.name, f, "application/pdf")}
            data = {
                "chat_id": chat_id,
                "caption": caption,
                "parse_mode": "Markdown"
            }
            resp = requests.post(url, data=data, files=files, timeout=30)
            result = resp.json()

            if result.get("ok"):
                print("PDF successfully delivered to Telegram!")
                return True
            else:
                print(f"Telegram API Error: {result.get('description')}")
                return False
    except Exception as e:
        print(f"Exception while sending to Telegram: {e}")
        return False

if __name__ == "__main__":
    status = test_telegram_connection()
    print("Connection status:", status)
