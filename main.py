import functions_framework
from fin_digest import generate_edition, cmd_send
from telegram_dispatcher import send_pdf_to_telegram

@functions_framework.http
def daily_digest_http(request):
    """
    Google Cloud Function entry point.
    Triggered via HTTP by Google Cloud Scheduler every morning at 8:00 AM IST.
    """
    try:
        # Generate and dispatch to Telegram
        cmd_send()
        return ("Daily Finance Digest successfully sent to Telegram!", 200)
    except Exception as e:
        return (f"Error generating/sending digest: {str(e)}", 500)
