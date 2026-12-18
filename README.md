# The Daily Capital Dispatch & Masterclass

[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![GitHub Actions](https://img.shields.io/badge/Scheduled-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)](.github/workflows/daily_digest.yml)
[![PDF Engine](https://img.shields.io/badge/PDF-ReportLab-0A192F)](https://www.reportlab.com/)
[![Telegram Bot API](https://img.shields.io/badge/Delivery-Telegram%20Bot-26A5E4?logo=telegram&logoColor=white)](https://core.telegram.org/bots/api)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An automated **2-page daily financial intelligence & education pipeline** built in Python. Every morning at **8:00 AM IST**, it aggregates breaking market news from **The Economic Times**, **Google Finance**, and **Yahoo Finance**, pairs it with **4 deep-dive financial masterclass concepts**, renders a publication-grade 2-page PDF, and dispatches it directly to **Telegram**.

---

## Sample Output Preview

<table>
  <tr>
    <th align="center">Page 1 — Daily Finance News ("In Short")</th>
    <th align="center">Page 2 — 4-Concept Financial Masterclass</th>
  </tr>
  <tr>
    <td width="50%"><img src="docs/preview_page_1.png" alt="Page 1 - Daily Capital Dispatch" /></td>
    <td width="50%"><img src="docs/preview_page_2.png" alt="Page 2 - Daily Financial Masterclass" /></td>
  </tr>
</table>

---

## Key Features

### Page 1: Curated Finance Intelligence (In Short)
- **Multi-Source Aggregation**: Pulls live RSS feeds across three global market perspectives:
  - **The Economic Times** — Indian equities, corporate earnings, RBI/SEBI policy, primary markets.
  - **Google Finance** — Global macroeconomics, sovereign yields, central banks, cross-border trade.
  - **Yahoo Finance** — Wall Street equities, tech capital flows, commodities, derivatives sentiment.
- **Smart Deduplication & Cleaning**: Strips HTML/boilerplate, removes near-duplicate headlines via keyword overlap, and produces crisp 2-sentence summaries.
- **Signal Classification**: Automatically tags each headline with an analytical **Key Signal** (e.g., *Monetary Policy & Yields*, *Earnings & Cash Flows*, *Tech Capex & Semis*).

### Page 2: The Daily Financial Masterclass (4 Concepts / Day)
- **4-Pillar Daily Rotation**: Selects 4 distinct mental models daily across:
  1. **Macro & Monetary Plumbing** *(Yield Curve Inversion, Carry Trade Unwinds, Overnight Repo Market)*
  2. **Corporate Valuation & Strategy** *(ROIC vs. WACC, Negative Working Capital Float, Operating Leverage)*
  3. **Derivatives & Market Microstructure** *(Gamma Squeezes, Order Book Depth & Slippage, Contango & Roll Yield)*
  4. **Wealth Strategy & Behavioral Finance** *(Sequence of Returns Risk, Kelly Criterion, Disposition Effect)*
- **High-Comprehension Breakdown**: Every concept is taught across four structured layers:
  - **The Intuition** — Plain-English analogy without textbook jargon.
  - **The Mechanism** — Exact formulas, balance-sheet mechanics, or dealer hedging dynamics.
  - **Real-World Case** — Historical or modern market precedent (e.g., SVB 2023, BoJ 2024 carry unwind, Amazon cash float).
  - **Investor's Takeaway** — Actionable rule for capital allocation.

---

## System Architecture

```
  ┌───────────────────────────┐
  │  Cloud / Local Scheduler  │  GitHub Actions (02:30 UTC / 8:00 AM IST)
  │  (or GCP Cloud Scheduler) │  or Google Cloud Functions / macOS launchd
  └─────────────┬─────────────┘
                │
                ▼
  ┌───────────────────────────┐     ┌──────────────────────────────┐
  │    news_aggregator.py     │     │      concept_engine.py       │
  │ • Economic Times RSS      │     │ • 4-Pillar Rotating Bank     │
  │ • Google Finance RSS      │     │ • Intuition / Mechanics      │
  │ • Yahoo Finance RSS       │     │ • Case Study / Takeaway      │
  │ • Dedupe & Signal Tagger  │     └──────────────┬───────────────┘
  └─────────────┬─────────────┘                    │
                └──────────────────┬───────────────┘
                                   ▼
                     ┌──────────────────────────┐
                     │     pdf_generator.py     │
                     │ • ReportLab Layout       │
                     │ • Custom NumberedCanvas  │
                     └─────────────┬────────────┘
                                   │
                                   ▼
                     ┌──────────────────────────┐
                     │  telegram_dispatcher.py  │
                     │ • Sends 2-Page PDF +     │
                     │   Executive Summary      │
                     └──────────────────────────┘
```

---

## Project Structure

```text
finance-daily-digest/
├── .github/workflows/
│   └── daily_digest.yml      # GitHub Actions cloud cron (8:00 AM IST daily)
├── docs/
│   ├── preview_page_1.png    # Sample Page 1 render
│   └── preview_page_2.png    # Sample Page 2 render
├── config.py                 # Feed URLs, palette constants, environment config
├── news_aggregator.py        # RSS parser, XML-safe sanitizer, deduplicator, signal tagger
├── concept_engine.py         # Curated 4-pillar financial masterclass engine
├── pdf_generator.py          # ReportLab 2-page PDF builder & page footer canvas
├── telegram_dispatcher.py    # Telegram Bot API client (sendDocument + connection check)
├── fin_digest.py             # CLI entrypoint (preview, generate, send, setup-telegram)
├── main.py                   # Google Cloud Functions HTTP entrypoint
├── requirements.txt          # Python dependencies
├── .env.example              # Environment variable template
└── LICENSE                   # MIT License
```

---

## Quick Start (Local)

### 1. Clone & Install
```bash
git clone https://github.com/baniket27/finance-daily-digest.git
cd finance-daily-digest

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure Telegram Bot Credentials
1. Message [`@BotFather`](https://t.me/BotFather) on Telegram → `/newbot` → copy your **Bot Token**.
2. Start your new bot, then message [`@userinfobot`](https://t.me/userinfobot) to get your numeric **Chat ID**.
3. Copy `.env.example` to `.env` (or run the interactive setup wizard):
```bash
cp .env.example .env
# Edit .env with your TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID
```
Or run:
```bash
python fin_digest.py setup-telegram
```

### 3. CLI Commands
```bash
python fin_digest.py preview         # Fetch news, build PDF, and open in macOS Preview
python fin_digest.py generate        # Build today's PDF into output/
python fin_digest.py send            # Build today's PDF and deliver to Telegram
python fin_digest.py test-telegram   # Verify Telegram Bot Token and Chat ID
```

---

## Cloud Hosting (Zero-Server, Runs 24/7)

### Option A: GitHub Actions (Recommended — Free)
The included workflow [`.github/workflows/daily_digest.yml`](.github/workflows/daily_digest.yml) runs automatically every day at `30 2 * * *` UTC (**8:00 AM IST**).

1. Fork or push this repository to your GitHub account.
2. Go to **Settings → Secrets and variables → Actions** and add:
   - `TELEGRAM_BOT_TOKEN`
   - `TELEGRAM_CHAT_ID`
3. Trigger a test run anytime from **Actions → Daily Finance Digest Telegram Dispatch → Run workflow**.

### Option B: Google Cloud Functions + Cloud Scheduler
[`main.py`](main.py) provides an HTTP entrypoint (`daily_digest_http`) ready for **Cloud Functions (2nd gen)** triggered by **Cloud Scheduler** (`0 8 * * *` in `Asia/Kolkata`).

---

## License

Released under the [MIT License](LICENSE).
