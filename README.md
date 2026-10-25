# The Daily Capital Dispatch & Masterclass 📰🏛

An automated daily financial intelligence provider and 2-page publication engine designed for executives, analysts, and active investors.

Delivers a high-resolution 2-page PDF directly to **Telegram** every morning, or renders it on demand locally.

---

## 📄 Structure of the Daily 2-Page Digest

### **Page 1: Curated Finance Intelligence (In Short)**
Real-time aggregated market developments from three primary sources:
1. **The Economic Times**: Emerging markets, RBI monetary policy, D-Street flows, earnings releases, and SEBI regulations.
2. **Google Finance**: Global macroeconomic policy, central bank rate paths, US Treasuries, and institutional trends.
3. **Yahoo Finance**: Wall Street equity movements, capital asset flows, commodity trends, and corporate filings.
*Each news item includes a headline, a 2-sentence summary ("in short"), and an analytical **Key Signal** tag.*

### **Page 2: The Daily Financial Masterclass (4 Deep Concepts)**
Systematically teaches 4 core financial mental models every day with high mechanical comprehension across 4 rotating pillars:
- **Pillar 1:** Macroeconomics & Monetary Plumbing (Yield Curve Inversion, Carry Trades, Repo Markets)
- **Pillar 2:** Corporate Valuation & Balance Sheets (ROIC vs. WACC, Negative Working Capital Float, Operating Leverage)
- **Pillar 3:** Derivatives & Market Microstructure (Gamma Squeezes, Order Book Depth & Slippage, Contango vs. Backwardation)
- **Pillar 4:** Wealth Strategy & Risk Management (Sequence of Returns Risk, The Kelly Criterion, Loss Aversion Asymmetry)

*Every concept breaks down into:*
- **The Intuition:** Plain-English, jargon-free analogy ("Explain Like I'm 15").
- **The Mechanism:** The exact formula, balance-sheet flow, or dealer hedging dynamic.
- **Real-World Case Study:** Notable historical or contemporary crisis/success.
- **Investor's Takeaway:** Actionable mental model for real-world capital allocation.

---

## 🚀 Quick Start Guide

### 1. View Today's Edition Locally
```bash
cd /path/to/finance-daily-digest
./venv/bin/python fin_digest.py preview
```
*This fetches live news, builds today's 2-page PDF, renders preview images, and opens the PDF in your default viewer.*

---

### 2. Connect Telegram Delivery (1 Minute Setup)

To send the PDF directly to your Telegram chat every morning:

1. **Get Bot Token**:
   - Message [`@BotFather`](https://t.me/BotFather) on Telegram and send `/newbot`.
   - Name your bot (e.g. `Finance Digest`) and pick a username ending in `bot` (e.g. `MyDailyFinBot`).
   - Copy the HTTP API token provided.

2. **Get your Chat ID**:
   - Start a conversation with your new bot by pressing **Start**.
   - Open [`@userinfobot`](https://t.me/userinfobot) and press **Start** to copy your numeric `Id`.

3. **Save Credentials**:
   Run the interactive configuration wizard:
   ```bash
   ./venv/bin/python fin_digest.py setup-telegram
   ```
   Or edit `.env` directly:
   ```env
   TELEGRAM_BOT_TOKEN=123456789:ABCdefGhIJKlmNoPQRsTUVwxyZ
   TELEGRAM_CHAT_ID=987654321
   ```

4. **Test Delivery**:
   ```bash
   ./venv/bin/python fin_digest.py send
   ```

---

## ⏰ Automated Daily Delivery (Cron)

To receive your fresh 2-page PDF every morning automatically at **8:00 AM**:

Run:
```bash
./venv/bin/python fin_digest.py cron-setup
```
It prints the exact cron line for your system. Add it to your crontab with `crontab -e`:
```cron
0 8 * * * cd /path/to/finance-daily-digest && /path/to/finance-daily-digest/venv/bin/python3 fin_digest.py send >> output/cron.log 2>&1
```

---

## 🛠 Project Architecture

```
finance-daily-digest/
├── config.py                 # Configuration, feed endpoints, palette & styling
├── news_aggregator.py        # RSS parser, deduplicator, XML cleaner & signal tagger
├── concept_engine.py         # Curated 4-pillar deep finance concept database
├── pdf_generator.py          # ReportLab 2-page layout engine & NumberedCanvas
├── telegram_dispatcher.py    # Telegram Bot API client for PDF delivery
├── fin_digest.py             # Unified CLI (preview, generate, send, cron-setup)
├── requirements.txt          # Python dependencies
├── .env.example              # Template for API credentials
└── output/                   # Generated PDFs and preview images
    ├── Daily_Finance_Dispatch_YYYY-MM-DD.pdf
    ├── page_1.png
    └── page_2.png
```
