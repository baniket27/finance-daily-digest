from datetime import datetime

# Comprehensive Bank of Deep Finance Concepts
# Each concept contains:
# - Title & Pillar
# - The Intuition (Jargon-free analogy)
# - The Mechanics (The exact formula/process/reaction)
# - Real-World Case Study (Historical or modern event)
# - The Investor Rule (Mental model for decision making)

CONCEPT_BANK = [
    # --- Pillar 1: Macro & Monetary Mechanics ---
    {
        "id": "macro_yield_curve",
        "pillar": "Macro & Monetary Policy",
        "title": "Yield Curve Inversion & Duration Risk",
        "intuition": "Loaning money to the government for 10 years should pay more interest than loaning it for 3 months because the future is risky. When the 3-month rate pays MORE than the 10-year rate, the curve is 'inverted.' It means bond traders expect economic trouble ahead, forcing central banks to slash rates later.",
        "mechanics": "Bond prices and yields move inversely: Price = Coupon / (1 + r)^t. Long-duration bonds are hyper-sensitive to interest rate changes. When a bank holds 10-year bonds yielding 1.5% and rates jump to 5%, the market value of those bonds plunges by ~30% even if credit default risk is zero.",
        "case_study": "In 2023, Silicon Valley Bank held $120B+ of long-term government bonds bought at low yields. When the Fed hiked rates aggressively, SVB's bonds lost $15B+ in unrealized value. When depositors demanded cash, SVB was forced to sell these bonds at steep losses, triggering an immediate liquidity run.",
        "investor_rule": "Never confuse high credit safety with low interest rate risk. An asset can have 0% chance of default and still lose 30% of its market value if duration is mismanaged."
    },
    {
        "id": "macro_carry_trade",
        "pillar": "Macro & Foreign Exchange",
        "title": "The Currency Carry Trade & Unwind Cascades",
        "intuition": "Imagine borrowing money at 0.1% interest in Tokyo, converting it into US Dollars, and investing in US tech stocks or Treasury bills paying 5%. You pocket the 4.9% difference for free—as long as the Japanese Yen doesn't suddenly appreciate against the dollar.",
        "mechanics": "The carry trade relies on low foreign exchange volatility and a wide interest rate spread. The vulnerability is asymmetric: if the funding currency (Yen) appreciates even 5%, the entire year's yield advantage evaporates. Traders rush to buy Yen to close their debts, causing an explosive upward feedback loop in the Yen and massive forced sell-offs in equities.",
        "case_study": "In August 2024, the Bank of Japan raised interest rates by just 0.25%. This sparked a violent global carry trade unwind: the Yen surged, hedge funds were forced to liquidate hundreds of billions in US equities, and the Nikkei plummeted 12.4% in a single trading session.",
        "investor_rule": "The carry trade is 'picking up nickels in front of a steamroller.' When leverage is built on cheap foreign currency, sudden rate convergences trigger worldwide liquidity shocks."
    },
    {
        "id": "macro_repo_market",
        "pillar": "Macro & Financial Plumbing",
        "title": "The Overnight Repo Market: Wall Street's Pawn Shop",
        "intuition": "Wall Street firms and hedge funds need billions in cash every single night to fund their day-to-day trading. Instead of asking for an unsecured loan, they use Repurchase Agreements (Repos): they hand over US Treasuries as collateral overnight and buy them back the next morning for a fraction of a percent more.",
        "mechanics": "Repo = Cash Borrower posts Treasuries with a 'haircut' (e.g., 2% margin). The lender charges the Secured Overnight Financing Rate (SOFR). If confidence wavers or cash reserves dry up, repo rates spike unpredictably, instantly starving banks and shadow banks of short-term liquidity.",
        "case_study": "In September 2019, overnight US repo rates abruptly spiked from 2% to 10% in hours due to corporate tax payments and Treasury bond settlements colliding. The Fed had to inject hundreds of billions into repo desks to prevent a seizure of the US banking system.",
        "investor_rule": "Solvency means owning more than you owe; liquidity means having cash today. Financial crises almost never begin with insolvency—they begin with a sudden freeze in overnight repo liquidity."
    },

    # --- Pillar 2: Corporate Valuation & Financial Statements ---
    {
        "id": "corp_roic_wacc",
        "pillar": "Corporate Valuation",
        "title": "ROIC vs. WACC: The Engine of Real Value Creation",
        "intuition": "Revenue growth is meaningless if it burns more cash than it produces. If a bakery borrows money at 10% interest to open new branches, but those new branches only earn an 8% return, growing faster actually destroys wealth. Real value is only created when Return on Invested Capital (ROIC) beats the Cost of Capital (WACC).",
        "mechanics": "ROIC = NOPAT / Invested Capital. WACC = Weighted Average Cost of Capital (Debt & Equity). Economic Profit = Invested Capital × (ROIC - WACC). If ROIC > WACC, growth creates exponential compounding. If ROIC < WACC, every dollar of reinvested growth is value-destructive.",
        "case_study": "Commercial airlines historically grew passenger revenues by billions, but their ROIC averaged 5-6% while their cost of capital was 8-10%, repeatedly leading to bankruptcies. In contrast, Apple consistently generates ROIC above 50%, turning modest revenue gains into massive shareholder value.",
        "investor_rule": "A company with 8% revenue growth and 35% ROIC will vastly outperform a company with 25% revenue growth and 6% ROIC over a decade. Focus on capital efficiency, not top-line vanity metrics."
    },
    {
        "id": "corp_working_capital_float",
        "pillar": "Corporate Strategy",
        "title": "Negative Working Capital: Operating on Other People's Cash",
        "intuition": "Most businesses have to pay for inventory upfront and wait months to get paid by customers—tying up cash. A rare elite business collects money from customers immediately, but negotiates with suppliers to pay them 90 days later. That 90-day buffer acts as an interest-free loan from suppliers to fund infinite business expansion.",
        "mechanics": "Cash Conversion Cycle (CCC) = Days Inventory Outstanding (DIO) + Days Sales Outstanding (DSO) - Days Payable Outstanding (DPO). When CCC is negative, the business generates positive operating cash flow before it even incurs costs, eliminating the need for bank loans or equity dilution.",
        "case_study": "Amazon famously runs on negative working capital: a customer pays for a book with a credit card today (Day 0), the book ships in 2 days (Day 2), but Amazon doesn't pay the publisher for 60 to 90 days. This multi-billion dollar 'float' funded Amazon's AWS servers and warehouse network without debt.",
        "investor_rule": "Negative working capital is the ultimate compounding moat. It allows a business to self-fund explosive expansion using supplier credit rather than diluting shareholders."
    },
    {
        "id": "corp_operating_leverage",
        "pillar": "Corporate Valuation",
        "title": "Operating Leverage: The Double-Edged Margin Multiplier",
        "intuition": "If you run a software company, writing the first software program costs $10 million, but sending the 100,000th copy to a customer costs $0. Once your fixed costs are covered, almost every single dollar of new sales flows straight to net profit. That is high operating leverage.",
        "mechanics": "Degree of Operating Leverage (DOL) = % Change in EBIT / % Change in Revenue = Contribution Margin / Operating Profit. High Fixed Costs + Low Variable Costs = Extreme DOL. A 10% increase in revenue can trigger a 60% surge in operating profit—but a 10% drop in revenue can instantly wipe out profits.",
        "case_study": "Semiconductor foundries like TSMC have enormous fixed costs (a single advanced fab costs $20B+). When chip demand climbs 15%, TSMC's profits double. But during semiconductor down-cycles, fixed depreciation costs stay rigid, causing brutal margin compression.",
        "investor_rule": "Companies with high operating leverage produce life-changing returns during economic upswings, but turn into toxic traps during demand contractions. Always monitor fixed vs. variable cost structures."
    },

    # --- Pillar 3: Market Microstructure & Derivatives ---
    {
        "id": "deriv_gamma_squeeze",
        "pillar": "Derivatives & Market Structure",
        "title": "The Mechanics of a Gamma Squeeze",
        "intuition": "When retail traders buy out-of-the-money call options, they think they are betting against other traders. In reality, they are buying from Market Makers (like Citadel). Market makers do not take directional bets—they want to stay market-neutral. To hedge their risk, they are mechanically forced to buy actual stock as the price rises.",
        "mechanics": "Delta measures how an option price moves per $1 stock move. Gamma is the rate of change of Delta. As a stock nears the strike price of sold calls, Gamma peaks, forcing Market Makers to buy exponentially more underlying shares to maintain delta neutrality (Delta Hedging), fueling an explosive upward loop.",
        "case_study": "In January 2021, millions of retail investors bought short-dated call options on GameStop (GME). Market makers who sold those options were forced to purchase millions of actual GME shares every hour to hedge their rapidly escalating Delta, launching the stock from $20 to $480 in days.",
        "investor_rule": "Options don't just reflect stock prices—derivatives now dictate underlying equity moves. When short-dated call volume eclipses daily share volume, price action is driven by dealer hedging, not company fundamentals."
    },
    {
        "id": "deriv_order_book_liquidity",
        "pillar": "Market Microstructure",
        "title": "Market Depth vs. Quoted Price: Why Big Orders Move Markets",
        "intuition": "The price you see on Google or Yahoo Finance is only the price of the very last trade (often for just 10 shares). It does NOT mean you can sell 100,000 shares at that exact price. Think of the order book as a pyramid: as you sell larger blocks, you chew through the buyers willing to pay top dollar and get executed at lower and lower tiers.",
        "mechanics": "Bid-Ask Spread + Order Book Depth = True Execution Cost. Slippage = Executed Average Price - Quoted Midpoint Price. When market depth is thin, high-frequency algorithms (HFAs) detect aggressive market orders and step back their bids, causing 'liquidity air pockets.'",
        "case_study": "During the 2010 Flash Crash, a single mutual fund algorithmic sell order in E-mini S&P futures hit an order book drained of market maker depth. The resulting cascade triggered an immediate 1,000-point drop in the Dow Jones Industrial Average within 15 minutes before bouncing back.",
        "investor_rule": "Quoted price is an illusion; available depth is reality. In times of market stress, bid-ask spreads widen and liquidity evaporates instantly. Always use limit orders on large trades."
    },
    {
        "id": "deriv_contango_backwardation",
        "pillar": "Commodities & Futures",
        "title": "Contango vs. Backwardation & The Roll Yield",
        "intuition": "If you buy a crude oil futures contract expiring in 6 months, should it cost more or less than oil delivered right now? If future contracts cost more, the market is in 'Contango' (you pay for storage and insurance). If future contracts cost less, the market is in 'Backwardation' (traders want oil in hand immediately).",
        "mechanics": "Futures price = Spot Price × (1 + Risk-Free Rate) + Storage Costs - Convenience Yield. When rolling expiring contracts forward in Contango, an investor must sell the cheap expiring contract and buy the expensive future contract. This monthly gap creates a relentless negative 'Roll Yield.'",
        "case_study": "The United States Oil Fund (USO) tracked crude oil. Between 2008 and 2020, crude oil prices fluctuated, but USO lost over 90% of its value simply by perpetually rolling futures contracts in deep Contango, bleeding billions in roll yield decay.",
        "investor_rule": "Never hold commodity ETFs that use futures contracts as long-term buy-and-hold investments. Persistent contango will grind your capital to dust even if the underlying commodity doesn't crash."
    },

    # --- Pillar 4: Wealth Strategy & Risk Management ---
    {
        "id": "wealth_sequence_of_returns",
        "pillar": "Portfolio Risk Management",
        "title": "Sequence of Returns Risk: The Retirement Killer",
        "intuition": "Two investors can achieve the exact same 7% average annual return over 25 years. But if Investor A suffers severe market crashes in the first 3 years of retirement while withdrawing living expenses, they run out of money completely. Investor B, who experiences the crashes at the end, ends up with millions.",
        "mechanics": "When you are accumulating wealth, market dips let you buy shares cheaper (Dollar Cost Averaging). But when you are withdrawing cash in retirement, selling depressed shares locks in irreversible capital loss, destroying the principal needed to generate future compounding returns.",
        "case_study": "An investor retiring in 2000 with $1,000,000 withdrawing $50,000/year ran out of money in 16 years due to the 2000-2002 dot-com crash hitting upfront. An identical portfolio retiring in 1982 with identical average returns grew to over $3,500,000 because strong returns occurred in the initial years.",
        "investor_rule": "Average portfolio return is a dangerous vanity metric in drawdown phase. Manage the first 5 years of retirement with a 2-year cash or short-term bond buffer to survive poor early sequence returns."
    },
    {
        "id": "wealth_kelly_criterion",
        "pillar": "Risk & Position Sizing",
        "title": "The Kelly Criterion: Optimal Bet Sizing Without Ruin",
        "intuition": "Even if you have an investment with an 80% chance of doubling your money, if you bet 100% of your net worth on it, you will eventually hit the 20% loss scenario and go bankrupt. The Kelly Criterion solves this math problem: exactly how much of your portfolio should you allocate to maximize growth while mathematically guaranteeing you never go broke?",
        "mechanics": "Kelly % = (p × b - q) / b, where p = probability of winning, q = probability of losing (1 - p), and b = payoff odds (net winnings / stake). If an edge exists, Kelly dictates the exact mathematical threshold where compounded long-term wealth growth rate is maximized.",
        "case_study": "Legendary hedge fund manager Ed Thorp used the Kelly Criterion to crush Las Vegas casinos in blackjack and later ran Princeton Newport Partners, compounding market-neutral hedge fund returns for nearly 30 years without a single losing year.",
        "investor_rule": "Most investors fail not because their stock picks were wrong, but because their position sizing was reckless. Professional hedge funds use 'Half-Kelly' (50% of the theoretical Kelly size) to guard against estimation error and volatility."
    },
    {
        "id": "wealth_loss_aversion_disposition",
        "pillar": "Behavioral Finance",
        "title": "The Disposition Effect & Loss Aversion Asymmetry",
        "intuition": "Human psychology is hardwired to hate losing money roughly twice as intensely as we enjoy winning the same amount. To avoid admitting a mistake, investors hold on to losing stocks for years hoping they break even, while quickly selling winning stocks to lock in tiny gains. This is 'cutting your flowers and watering your weeds.'",
        "mechanics": "Prospect Theory (Kahneman & Tversky): The utility curve is S-shaped, concave for gains and convex for losses. Investors become risk-seeking when facing a loss (gambling that it bounces back) and risk-averse when sitting on a gain (hastily selling). Over time, portfolios accumulate low-quality decliners and shed high-quality compounders.",
        "case_study": "Extensive brokerage data analyzing millions of retail investor trades showed that winners were sold 50% more frequently than losers, but the sold winning stocks went on to outperform the retained losing stocks by an average of 3.4% over the subsequent 12 months.",
        "investor_rule": "Treat every position in your portfolio as if you bought it this morning. If you wouldn't buy it at today's price with fresh cash, sell it today regardless of whether you are in profit or in loss."
    }
]

def get_daily_concepts(day_offset: int = 0):
    """
    Selects 4 high-comprehension concepts covering all 4 core pillars:
    1. Macro & Monetary Mechanics
    2. Corporate Valuation & Capital Allocation
    3. Derivatives & Market Microstructure
    4. Wealth Strategy & Risk Management
    """
    today = datetime.now()
    # Use day of year to deterministically rotate concepts each day
    day_num = today.timetuple().tm_yday + day_offset
    
    macro_concepts = [c for c in CONCEPT_BANK if "Macro" in c["pillar"]]
    corp_concepts = [c for c in CONCEPT_BANK if "Corporate" in c["pillar"]]
    deriv_concepts = [c for c in CONCEPT_BANK if "Derivatives" in c["pillar"] or "Market" in c["pillar"] or "Commodities" in c["pillar"]]
    wealth_concepts = [c for c in CONCEPT_BANK if "Wealth" in c["pillar"] or "Risk" in c["pillar"] or "Behavioral" in c["pillar"]]
    
    selected = [
        macro_concepts[day_num % len(macro_concepts)],
        corp_concepts[day_num % len(corp_concepts)],
        deriv_concepts[day_num % len(deriv_concepts)],
        wealth_concepts[day_num % len(wealth_concepts)],
    ]
    return selected

if __name__ == "__main__":
    concepts = get_daily_concepts()
    for i, c in enumerate(concepts, 1):
        print(f"[{i}] {c['title']} ({c['pillar']})")
        print("  Intuition:", c['intuition'][:100], "...")
