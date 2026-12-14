# FinSi Version 3 (branch `version3`)

Built on Version 2. Every calculation is unchanged; this version changes what you see first
and how you ask "what if?".

## Run it
    cd ~/Downloads/RetirementPlan/Code-v3
    ./scripts/run_version3.sh            # http://127.0.0.1:8900/
    ./scripts/stop_dashboard.sh 8900     # to stop

It uses a copy of your data in `Code-v3/data`, so your original app (8898) and Version 2 (8899)
are not touched.

## What changed
1. **Three tabs instead of eight:** **Today**, **My Plan**, **Explore** (plus Setup). The old
   pages live as small tabs under My Plan (Assets & Debts, Real Estate, Income & Expenses,
   Accounts, Actual Spending, Positions, Budget vs Actual) and Explore (Will my money last?,
   Risk & Suggestions, Drawdown Planning, Legacy Planning). The "More tools" button is gone.
2. **A ring gauge for the verdict.** The chance your money lasts is a ring with the answer in
   words beside it.
3. **Live answers.** On Today, two sliders (spending, retirement age) update the chance of
   lasting as you drag. The quick chips (spend 10% less, retire 2 years later, claim Social
   Security at 70) also answer instantly. Nothing is saved.
4. **"What changed since last time"** in one sentence under the verdict, for example
   "Since Sep 20, your net worth is up $12,300, mostly from investments. Your chance of lasting
   is steady at 88%."
5. **Suggested spending from your real transactions.** On Income & Expenses, a card lists real
   spending categories that are not in your plan yet. Tick the ones you want and press Add.
6. The quick tour now describes Today / My Plan / Explore.
7. **Fin, the robot guide.** In the setup wizard a small robot says what each step is for in a
   speech bubble and can say it out loud (**Hear this**; **Voice on/off** is remembered). Fin
   also narrates the tutorial video.
8. **Tax buckets moved to Linked Accounts.** The "resources by source" table (tax bucket and owner
   of every account) and "Split a linked account across tax buckets" now live at the bottom of
   Linked Accounts. Drawdown Planning keeps a link to them.
9. Clearer "show more" toggles (chevron badge, larger label); the safe-spending confidence level
   you pick is remembered on the Summary; header buttons stay at the top right.
10. **Every tab leads with its answer, then the detail.**
    - *Will my money last?* shows the chance and chart first, then the stress scenarios (Great
      Depression, dot-com bust, year-by-year returns), then the biggest levers, assumptions,
      saved scenarios and safe spending. The year-by-year numbers are open by default. Social
      Security details are folded below.
    - *Drawdown Planning* and *Legacy Planning* open with "this year's plan" and the year-by-year
      sequence or strategy comparison; background cards move down.
    - *Summary* order: plan on track, where you stand, summary insight, spending sources, what you own and owe, total asset over time, data check, then "What should I do next?" at the end.
    - *Income & Expenses* and *Accounts* and *Positions*: the tables come first and the charts
      last. *Risk & Suggestions*: your risk choice, then "what to do in each account", then the
      mix by institution.
    - "If you sold your real estate" now appears only on *Will my money last?*; Drawdown and Legacy link to it.
    - The Simple/Full switch is removed; every tab and tool is always shown. The header button is now "Report Download". The Tutorial page lists the User guide above the video.
    - The tutorial video is now two videos (Setting up; A tour of every screen), narrated by an illustrated presenter named Fin instead of the robot. Every tab's "About this page" bar has a "Watch this screen" link that opens the screens video at that tab. A Quit button sits after the Theme button; the Setup Wizard is a banner at the top of Setup; the spreadsheet import is last on Setup.
    - Setup Wizard guide is now the person (Fin) as in the videos; the V3 videos were re-recorded with the new My Plan tab order.
11. **Plain / Technical wording switch.** A **Wording** button in the header (next to Theme) flips
    every page between everyday words (the default) and the full financial wording. Plain mode
    uses short, friendly sentences ("Bad-luck case", "Count in my plan?", "Pre-tax retirement")
    and keeps the technical term behind the small "i". Page names (Drawdown Planning, Legacy
    Planning, Budget vs Actual) never change. It only changes words. No number changes.
    The choice is saved. A view-only login can switch it too.
    - The words live in `source/webapp/plain_rules.py`; `source/webapp/wording.py` applies them
      after a page is built. Technical mode applies nothing, so it is the original wording.
    - Grammar fixes in both modes: a spaced `--` is shown as a proper dash; "Total assets over
      time"; "an 11.0% rate"; "percentage points less in bonds than your goal"; "modeled",
      "organized".
12. **Debt paydown over time (Assets & Debts).** A "Debt paydown over time" chart now sits right
    under the Liabilities table. It follows every liability and every home mortgage (your share of
    the loan) one point a day, with a "paid down $X since DATE" headline (falling is green). The
    default line is All debts (liabilities plus mortgages); chips plot Liabilities, Home mortgages
    or any single debt, in $ or % change. Each debt's own history starts the day this ships
    (new table `debt_balance_snapshots`, filled by the same daily capture as net worth); the
    Liabilities total already had history. A workbook re-import keeps the history of imported
    loans and properties (matched by name).
13. **Trading tab (Alpaca practice account).** A new *Trading* tab (Explore menu, owner login only) connects to your
    Alpaca **paper** account: practice account value, cash, buying power, positions with gain/loss, and recent orders
    (open ones can be cancelled). A practice order ticket works in two steps: *Preview* prices and size-checks the
    order, then *Place practice order* sends exactly that order once. Safety is built in code, not just the page:
    the only host used for trading is Alpaca's paper host (live keys and live trading are not supported), one
    order is limited to $25,000, a market order needs a recent price to be sized, and the confirm step needs a
    single-use token that expires in 5 minutes. The key pair is stored in the Keychain vault, checked with Alpaca
    before it is saved, and removable with *Disconnect*. Practice balances are never counted in net worth or the
    plan. Code: `source/collector/alpaca.py`, `source/webapp/pages/trading.py`.

    **Live (real-money) trading, added to the Trading tab.** *Trading* is now its own main icon next to
    Explore, with two pages: the practice account and a separate **Live account (REAL money)** page. Live
    keys are stored apart from the practice keys and checked with Alpaca before saving. Live trading is
    **off** until you type `TRADE REAL MONEY`; it then stays on for 8 hours and switches itself off (or turn
    it off any time). While it is on, every order still needs *Preview*, then you must **type the symbol again**
    to send it. You set a per-order limit and a per-day limit (defaults $2,000 and $5,000; the app never allows
    more than $25,000 per order or $50,000 per day), the daily total counts what this app already sent today,
    and every real-money order sent is recorded in an audit list on the page. Cancelling an order never needs the
    switch. Removing the live keys also switches live trading off. Code: `source/webapp/trading_api.py`,
    `source/common/db/live_trading.py`.

14. **Summary: a quick glance first, detail on tap.** Today now opens with the answer (plan check and the three
    headline numbers), then *What should I do next?*, where you stand toward independence, and a one-line
    what-if. The longer cards -- where the money comes from, the plan projection, what you own and owe, trends
    and mix, and the data check -- sit under single-line bars that open on tap (the data check opens by itself when
    it has something to fix). The alerts card shows the top two and a "Show N more" link.

15. **Client-ready plan report.** *Report Download* now produces an adviser-style review for the household, under
    the FinSi name only: (1) your plan at a glance with the top three recommendations and a suggested review
    date, (2) goals and where you stand, (3) good / expected / bad market scenarios by year plus a replay of
    past market crashes, (4) the income and tax picture for the retirement years, and (5) assumptions and an
    "Important information" disclosures list. Each part starts on its own printed page, with page numbers; save it
    as a PDF from the print window. Code: `source/webapp/pages/report.py`.

16. **Fix: amounts typed into the Add forms and the live-trading limits no longer vanish.** The comma
    formatting for dollar boxes was also being applied to number-type boxes (which cannot hold "12,345"), so the
    browser wiped the value when you tabbed away. It now formats text boxes only. Affects the Add dialogs and
    the live-trading "Most per order / Most per day" boxes.

17. **Technical detail in the "i" pop-ups, and longer tables folded.** Every main tile and card now has a
    collapsible *Technical detail* section in its "i" pop-up: how the figure is calculated (formulas, steps, the
    tax tables and RMD divisors used), the assumptions and limits, where the numbers come from, and the terms.
    It stays precise whichever wording mode is on, and opens by default in Technical mode. The text lives in
    `source/webapp/explain_tech.py`. The longest tables now sit under one-line bars that open on tap: Actual Spending's
    *All transactions* (it opens by itself when you click a chart bar to filter it), Drawdown's *Year-by-year
    withdrawal sequence*, Legacy's *Year-by-year projection*, and Risk's *Your mix by institution*.

18. **Trading: quote, rating and advanced chart (practice and live pages).** A new *Quote and chart* card sits above the
    order form on both Trading pages (and works while live trading is off, since it only reads prices). Type a symbol,
    or click a position's symbol, to see the price and today's change, open / high / low / previous close, volume,
    bid and ask, a **day-range** bar and a **52-week-range** bar, short / medium / long **trends**, and a **technical
    Buy / Sell rating** (Strong Buy to Strong Sell) with each signal explained: price versus the 20, 50 and 200-day averages,
    the 20-day versus the 50-day, RSI, MACD and volume. The chart shows candles with the moving averages (VWAP on the
    1-day view), a **volume** panel with its 20-day average and an **RSI(14)** panel with its 30 / 70 bands, for 1D, 1M,
    3M, 6M and 1Y; move over it to read any bar. "Use SYMBOL in the order form" copies the symbol into the ticket.
    Prices come from Alpaca's free IEX feed (so volume is IEX's share, and the pop-up says so). The rating is a count of
    chart signals, not advice, and nothing here places an order. Code: `source/reporting/technicals.py`,
    `source/webapp/pages/quote_chart.py`, `source/webapp/pages/quote_panel.py`, route `/api/alpaca/quote`.

19. **Stock Analysis tab, watchlist, and Live account first.** *Quote and chart* moved off the Trading pages into a
    **Stock Analysis** page, with a new **Watchlist** table above it. The watchlist keeps your tickers (up to 50,
    with an optional note each) and shows price, day change, a day-range bar, a 52-week-range bar, volume, RSI (green at
    30 or less, red at 70 or more), short / medium / long trend arrows and the technical Buy / Sell rating; click a
    heading to sort, click a symbol to open its chart below, add several tickers at once ("AAPL, MSFT"), and prices
    refresh by themselves every minute. The whole list costs two Alpaca calls (one for quotes, one paged call for daily
    bars). The tab reads prices with the practice keys, or the live keys when only those are saved; it never places an
    order, and owner only like Trading. From a quote, buttons add it to the watchlist or open the practice or live
    order form with the symbol filled in. The **Trading** tab now has a section row like My Plan
    and Explore: **Live Account**, **Stock Analysis**, **Practice Account** (the tab opens on Live Account), and a
    position's symbol opens in Stock Analysis. Code:
    `source/webapp/pages/stock_analysis.py`, `source/webapp/pages/watchlist.py`, `source/common/db/watchlist.py`,
    `alpaca.get_bars_multi` / `get_snapshots`, routes `/api/watchlist/*`.

20. **Stock Analysis: company names, news, and a Trade button.** Every ticker now shows its company or fund name (under
    the symbol in the watchlist, beside it on a quote). Names are looked up once from Alpaca and remembered. A quote
    also lists **Latest news** about the stock (headline, source, how long ago, a short summary; links open the
    publisher's page in a new tab), and shows a note instead when news can't be loaded. Each watchlist row, and each
    quote, has a **Trade** button that opens the Live Account page with the symbol already in the order form (if live
    trading is off, the page says to turn it on first and keeps the symbol). Nothing is sent until you preview and
    confirm there, as before. Code: `alpaca.get_asset_name` / `get_news`, `quote_chart.company_names`, table `symbol_names`.

21. **Current price in the order form (practice and live).** Under the order form, the symbol you type (or arrive with
    from a Trade button) shows its current price, today's change, bid and ask and the time of the last trade, with
    one-click choices: **Market** (fills at about this price), **Limit at the price**, **Limit at bid**, **Limit at ask**
    (these fill in the Type and Limit price boxes). It refreshes every 20 seconds, says that free IEX prices can lag
    the full market, and is read-only. Route `/api/alpaca/price`, `quote_chart.build_price`.

22. **Full account numbers: why only four digits show, and a button to fix it.** The Accounts page's "show / hide all"
    switch reveals whatever number is stored, but Plaid only shares a full account and routing number for checking,
    savings and cash accounts at a bank that has been allowed the **Auth** product, and never for investment, loan or
    credit-card accounts. The Accounts page now says how many deposit accounts are showing only four digits and why,
    and Setup has a new **Enable full account numbers** button next to each such bank (the same one-time Plaid
    window as Enable Transactions; press Sync now afterwards). Code: `link_item.enable_auth_for_item`,
    route `/api/plaid-connect-auth`.

23. **Auto-push to GitHub.** `bash scripts/install_auto_push.sh` (once, on the Mac) sets up a background job that every
    5 minutes pushes master, version2 and version3 to GitHub if they have new commits, using the GitHub login your own
    Keychain already holds. It only does a plain push (never forced), never asks for a password, and logs to
    `~/Library/Logs/finsi-auto-push.log`. `bash scripts/auto_push.sh --dry-run` shows what it would push;
    `bash scripts/install_auto_push.sh --remove` turns it off.

24. **Investment balance chart: pick the lines.** The *Investment balance over time* chart now has **All**, **None** and
    **Total only** buttons, and every account name under it is a button that shows or hides that line. The chart redraws
    for what is showing and re-fits its scale (so one small account can be read on its own), and the headline change
    follows the lines showing. Works for any chart drawn with `_multi_line_chart_html`.

25. **One standard for every graph.** All charts now follow the Net Worth chart's look: labelled axes (the Investment
    balance chart gained *Balance* / *Date* axis titles, a y-axis with dollar ticks, an x-axis with dates, a dotted
    guide line and a hover box listing every visible line's value for that day; the Monte Carlo chart gained
    *Balance* / *Year* titles), and the same styled hover box everywhere. The pie/donut wedges and the bar charts
    used to show a slow, plain browser tooltip; they now show the shared box (name, amount and percent, and a
    "Click to filter" hint) instantly, and it also appears when you tab onto a wedge. The trend line and Monte Carlo
    hover boxes were restyled to match. One shared handler (`data-ctip` attributes, `_tip_attrs` in `charts.py`)
    draws them, so any future chart gets the same behaviour. The log-scale chart also shows more gridline values
    when the balances sit within one decade.

26. **Watchlist always shows what you saved.** The saved tickers (and notes) are kept in the database and now appear the
    moment the Stock Analysis page opens, drawn from the database, with prices filling in after. If prices cannot be
    read (Alpaca down or offline, keys missing or not yet readable after a restart) the list is still shown with
    "Price not available right now" and the reason, instead of looking empty. The watchlist is also shown when no
    Alpaca keys are saved yet (the connect prompt sits above it). Code: `watchlist.stored_rows`, `/api/watchlist/data`
    returns `warning` instead of failing.

27. **MACD crossover everywhere, and a prettier stock chart.** The *Quote and chart* card now says whether MACD is above
    or below its signal line and when it last crossed (bullish = up through, bearish = down through), the watchlist has
    a **MACD** column (a crossover from the last 5 trading days is highlighted, otherwise "Above / Below signal"; click
    the heading to sort), and the chart gained a **MACD panel** (histogram, MACD line, signal line, green up / red down
    triangles at each crossover). The chart itself was restyled: soft rounded panels, dotted gridlines, a price tag with
    the latest close on the right axis, red / green tinted overbought / oversold zones on RSI, smoother candles, and an
    instant floating hover box with open / high / low / close, volume, averages, RSI and MACD for the day under the
    pointer. Code: `technicals.macd_status`, `quote_chart.chart_html` / `macd_crosses`.

28. **Next earnings date, and an "Earnings this week" panel.** The watchlist has a **Next earnings** column (a report within
    7 days is highlighted; ETFs and funds show a dash because they do not report) and the *Quote and chart* card shows
    "Next earnings: Wed, Nov 6, 2026 (in 11 days)". A new **Earnings this week** card on the Stock Analysis tab lists, by
    day from Monday to Sunday, which tickers on your watchlist or held as stocks in your linked accounts report that
    week (tags say "watchlist" / "you own"; click one to open its chart; a company that already reported earlier in the
    week stays listed, tagged "reported"). Dates come from Yahoo Finance through the yfinance library the app already
    uses for industry names (Alpaca has no earnings calendar), are cached in the database (table `earnings_dates`) and
    refreshed about twice a day, so the page stays quick; if Yahoo cannot be reached the page says so and keeps the last
    known dates. Dates can change until the company confirms them. Code: `source/collector/earnings.py`,
    `pages/earnings_panel.py`, routes `/api/earnings` and `/api/earnings/week` (owner only).

29. **Compact watchlist.** The table now fits without sideways scrolling: the company name shows in the hover box over the
    symbol (instead of a second line), change % and change $ share one cell, the MACD and next-earnings cells are two-line,
    and the **Note** box is the last column.

30. **Real-money order status stays current.** The "Real-money orders sent from this app" table used to keep the status
    Alpaca gave at the instant the order was sent ("pending new"). It is now refreshed from Alpaca's own order list each
    time the Live Account page opens (and saved), so a filled order reads "filled: 1 at $343.62". Orders older than
    Alpaca's most recent 30 keep their last known status. Code: `live_trading.sync_statuses`.

31. **Sell button beside each position.** On the Live Account and Practice Account pages every position has a **Sell** button.
    It fills the order form below with a sale of that stock (all the whole shares you hold; change the number to sell
    fewer) and leaves Type on Market; switch Type to Limit and type your price to sell only at that price or better.
    Nothing is sent from the button: you still press Preview and (for real money) type the symbol to confirm. On a
    switched-off Live Account page it points you to the switch.

32. **Earnings card now covers this week and next, biggest holdings first.** The card is "Earnings this week and next" (two
    rows of Monday to Friday, weekends only when something reports). Held stocks are summed over your accounts and
    checked from the largest position down (the watchlist is always checked in full; up to 150 tickers, so only the
    smallest holdings can ever be skipped, and the card says how many). Within a day the biggest holding is listed
    first and each chip shows its share of the stocks in your linked accounts (e.g. AAPL 55%); the summary line names
    your biggest holding that reports. Code: `earnings_panel.week_universe/build_week`, `earnings.week_bounds(weeks)`.

33. **Add to watchlist now sits beside Trade on the quote card.** Look up a stock and the header shows **Add KLAC to watchlist**
    next to **Trade KLAC** (and again under the chart). Once saved it reads "On your watchlist (click to remove)" and
    removes it if pressed again. The separate "Add tickers" box on the watchlist was removed; an empty watchlist tells you
    to look a stock up below (or pick one of the examples). Code: `quote_panel.watchButton/quoteWatch`, `watchlist.watchHas`.

34. **Watchlist and Earnings cards start collapsed.** On Stock Analysis both cards show just their title (with a short count such as
    "5 stocks" or "3 tickers report in the next 2 weeks") and open when you click the title; they still load in the background so
    the counts are ready. Code: `<details class="card fold">` in `watchlist.py` and `earnings_panel.py`.

35. **IBKR and E*TRADE tabs (real money), and the Practice tab hidden.** The Trading row is now Alpaca | IBKR | E*TRADE | Stock Analysis
    (the Alpaca practice page still exists but is not offered for now). Each broker tab has: a connect card, account picker,
    balances, positions with a **Sell** button and a technical **Rating**, open and recent orders with **Cancel**, and the same
    preview-then-confirm ticket as Alpaca (type the symbol to send). All the safety rules are shared: live trading must be switched on
    (the phrase works from any of these tabs), the per-order limit and the **daily limit count every broker together**, the account
    sent by the page must be one the broker lists, a preview token works once for one broker and account, and every order is written
    to the audit log with the broker's name (`live_order_log.broker`). *IBKR* connects through IBKR's own Client Portal Gateway on this
    computer (address accepted only if it is localhost; you sign in to IBKR in your browser; if IBKR asks a question before accepting an
    order the app shows it and waits for "Send anyway", it never answers for you). *E*TRADE* uses OAuth 1.0a: save your consumer key and
    secret (Keychain), press Connect, approve in the browser and paste the code; the session ends every night. Code:
    `collector/ibkr.py`, `collector/etrade.py`, `collector/broker_common.py`, `webapp/broker_api.py`, `pages/broker_page.py`. **Not yet
    tried against the real brokers** (they cannot be reached from where this was built): the response shapes follow each broker's
    published API and are tested with simulated responses, so first use should be read-only (balances and positions), then a small order.

36. **Trade button chooses the account.** On the quote card the **Trade** button is a small menu (Alpaca, IBKR and, once its keys are
    saved, E*TRADE) that opens that account's order form with the symbol filled in; with one account it stays a plain button.
    The "Practice order" button was removed.

37. **Rating beside each position, and analysis on hover.** The Alpaca Live Account, IBKR and E*TRADE position tables show a **Rating**
    (Strong Buy to Strong Sell, the same technical rating as Stock Analysis) next to Sell, and hovering the symbol or the rating shows
    the signals behind it (bullish and bearish count, RSI, MACD crossover, trends). Needs Alpaca market-data keys saved (practice or
    live); without them the cell shows a dash. Code: `pages/position_ratings.py`, route `/api/ratings`.

38. **IBKR gateway port is found for you.** If the saved gateway address does not answer, the IBKR tab tries the usual ports on this
    computer (5000, 5001, 5500, 5555, 8888, 8443) and, when one answers, saves it and says so. The connect card now shows the
    Terminal command to start the gateway and where its port is set (`listenPort` in `root/conf.yaml`). Code: `ibkr.find_gateway`.

39. **IBKR gateway comes with the app and starts with it.** IBKR's Client Portal Gateway files are kept in `vendor/clientportal`
    (IBKR's own software, unchanged apart from `root/conf.yaml`: it listens on port 5757, a port private to this app, and its allow-list
    is cut down to this computer, 127.0.0.1, only) and are included in the Mac app by `scripts/build_mac_app.sh`. When the dashboard
    starts (`scripts/run_dashboard.sh`, the other run scripts and the Mac app all go through `dashboard.run`) it starts the gateway in the
    background unless one already answers on that port, and stops it when the app quits. The first start copies the files to the app's
    data folder (so the app itself is never written to) and runs IBKR's own `bin/run.sh root/conf.yaml` there. The IBKR tab has
    **Start gateway**, **Sign in to IBKR** (IBKR's own page: you still sign in to IBKR in the browser), **Stop gateway**, and a switch
    for starting with the app (on by default). Only that one fixed command is ever run. Java is not bundled: it must be installed on the
    Mac; if it is not, the app starts normally, the IBKR tab says so, and nothing else is affected. Set `FINSI_NO_GATEWAY=1` to skip
    the auto-start. Code: `collector/ibkr_gateway.py`, `dashboard.run`.
40. **Broker tabs: run a check, clear messages, all accounts.** The IBKR and E*TRADE tabs have a **Run a check** button that runs each read
    call in turn and shows what each returned as structure only (field names, types, list lengths: never balances, account numbers or
    tokens), so a tab that shows nothing can be diagnosed. Connect shows its progress inline. With more than one account the tab adds an
    **All accounts** card: each account's value, cash and buying power, the total, and every stock held added up across accounts.
    E*TRADE balances fall back through the other fields E*TRADE uses (cash vs margin accounts, missing real-time block) instead of
    showing $0. Code: `webapp/broker_api.py` (`_diagnose`, `_overview`), `collector/etrade.py` (`summary`).
41. **Live trading can stay on.** The turn-on form has **Keep it on until I turn it off** (ticked by default); without it live trading
    still switches itself off after 8 hours. Either way the phrase, the per-order and daily limits, the typed-symbol check and the audit
    log apply to every order, and **Turn live trading OFF now** works at any time. Code: `db/live_trading.py` (`arm(stay_on=)`, `is_persistent`).
42. **E*TRADE is production only.** The sandbox-keys option is gone; the tab shows the last four characters of the saved consumer key
    (and says if the secret is missing) so saved keys can be checked without showing them.
43. **Tax lots and cost basis, all accounts (E*TRADE).** **Show tax lots and cost basis** on the E*TRADE tab lists every purchase (lot) in
    every account the login can see: account, symbol, date bought, shares left, cost per share, cost basis, value now, gain, short/long
    term, with a subtotal per account, a grand total, and a CSV download. IBKR's gateway only reports one average cost per position
    (lots come from IBKR's Flex reports), and Alpaca reports average entry price, so those tabs keep showing the average cost.
    Code: `collector/etrade.py` (`lots`), `webapp/broker_api.py` (`_all_lots`, `/api/broker/lots`).
44. **Fewer sign-ins.** An E*TRADE session that went idle for two hours is renewed automatically instead of asking you to Connect
    (E*TRADE still ends every session at midnight US Eastern, which no program can extend). While the app runs it pings the IBKR
    gateway once a minute so a session you signed in to is not dropped for being idle (IBKR's own daily reset still applies).
    Code: `etrade.Client.json`, `ibkr_gateway.keepalive_once`.
45. **E*TRADE sign-in is easier to read.** The tab says "Signed in" while a session is valid; pressing Connect again no longer drops the
    current session until the new one is confirmed; and when E*TRADE rejects a session the message includes E*TRADE's own reason.
46. **Buy and Sell on every position** (IBKR and E*TRADE tabs): Buy fills the order ticket with that stock; Sell fills it with your shares.
    "Everything held, added up across accounts" is now collapsed, and only appears when two or more accounts hold stocks.
47. **Full positions table, sortable.** The IBKR and E*TRADE Positions table now has the same columns as E*TRADE's own portfolio view: last
    price, change $ and %, shares, price paid, day's gain $ and %, total gain $ and %, value, % of portfolio, rating, plus Buy/Sell. Click any
    heading to sort (click again to reverse; empty values always go last). E*TRADE supplies every column; IBKR's gateway has no day change, so
    those cells show "--" there. Total gain % and % of portfolio are worked out when the broker does not send them.
48. **IBKR balances by currency.** The IBKR tab adds a **Balances by currency** table (cash, stocks and total in each currency the account
    holds, the rate to the base currency, and the value in the base currency; empty currencies are hidden), and each position is shown
    in the currency it trades in, with its % of portfolio worked out in the base currency. Code: `collector/ibkr.py` (`ledger`),
    `webapp/broker_api.py` (`_add_currencies`).
49. **The IBKR gateway keeps running when FinSi quits.** Quitting and reopening FinSi no longer ends your IBKR sign-in: the gateway is
    started with the app only if nothing already answers on its port, and it is left running on quit. Only the **Stop gateway** button
    ends it. The gateway's process number is saved, so after the app is reopened the Stop button can still stop a gateway an earlier run
    started (only a process whose command line is this app's gateway, `root/conf.yaml`, is ever stopped). The app also turns macOS
    quit signals into a clean exit. Code: `ibkr_gateway.start_with_app` / `adopt_orphan` / `stop`, `dashboard._quit_cleanly`.
50. **Positions and tax lots in one table (E*TRADE).** Each stock in the Positions table has an arrow: click it to open that stock's lots
    right under it (date bought, price paid per share, shares, today's and total gain, value), and click again to collapse. Rows start
    collapsed. **Expand all lots** / **Collapse all** open and close every stock; sorting keeps each stock's lots with it. **Download
    every lot, all accounts (CSV)** replaces the old separate lots table. The lot's Sell button fills the ticket with that lot's shares
    (E*TRADE sells by the lot method set on your account). Code: `broker_page.py` (`lotRows`, `toggleLots`), `etrade.lots(symbol=)`.
51. **Orders collapse (IBKR and E*TRADE).** The Orders list starts collapsed with a count ("14 recent, 1 open"), opens with a click, and
    stays as you leave it when the page refreshes.
52. **Quieter broker tabs.** The Connect Interactive Brokers / Connect E*TRADE card is collapsible (it opens by itself when you are not
    signed in, and stays as you leave it). The long "Live trading is ON until ... Limit per order ... left today" line is replaced by a
    small "Live trading: ON / OFF" control with a Turn off button and a Limits link; the limits themselves are still enforced and are
    set on the Alpaca tab.
53. **Trading limits moved to Setup, one setting for every broker, no built-in cap.** Setup has a **Real-money trading limits** card:
    the most one order may be worth and the most that may be sent per day, applied to Alpaca, IBKR and E*TRADE together (the daily
    total adds all three). Either can be set to **No limit**. The old $25,000 per order / $50,000 per day maximums are gone; the
    practice (paper) account keeps its own small cap. The Alpaca tab now just shows today's total and a link to Setup. Every order
    still needs live trading on, a preview, the retyped symbol, and is written to the audit log. A request that leaves a limit out is
    refused (it never means "no limit"). Code: `db/live_trading.py` (`set_limits`, `NO_LIMIT`), `pages/setup.py`.
54. **All accounts at once.** The E*TRADE / IBKR / Alpaca-style broker pages with more than one account no longer open on whichever
    account happens to be first (which was often the empty one). They open on **All accounts**: the totals table, then every
    account's balances, positions (with expandable tax lots), currencies (IBKR) and a collapsed Orders section, one under the other.
    The "Show" menu still narrows to a single account, and Refresh keeps your choice. If you pick one account, or a broker has only
    one, the page looks as before. The order ticket gained an **Account** menu (set by the Buy/Sell button you press, hidden when
    there is one account), and Preview/Send/Cancel act on that account. Code: `broker_api._data` (`view`, `overview.accounts`),
    `pages/broker_page.py`.
55. **Order ticket at the top.** On the IBKR and E*TRADE tabs the order ticket now sits directly under the real-money warning, above
    Connect and the account data (it still only appears once you are connected). Code: `pages/broker_page.py`.
56. **Green and red gains.** In the broker positions table (and its tax-lot rows) every change / day's gain / total gain figure is green
    when positive and red when negative; zero stays plain. The colours come from the theme (brighter in dark mode). Code: `pages/broker_page.py`.
57. **Yahoo Finance when Alpaca is not available.** Stock Analysis (quotes, charts, rating, news, watchlist, company names), the
    ratings on your positions and the order form's price now fall back to Yahoo Finance (through the yfinance library already used for
    earnings dates) when Alpaca prices cannot be read: no Alpaca keys saved, Alpaca down / rejecting the keys / rate-limiting, or a
    ticker Alpaca's free IEX feed has no bars for. After an Alpaca outage the app skips Alpaca for a minute so screens do not wait on
    it. The screens say when prices came from Yahoo (its free data can lag a few minutes, and has no bid / ask). Reading prices never
    places an order, and order sizing / sending still uses the broker itself. Code: `collector/yahoo.py`, `collector/market_data.py`.
58. **Tabs come back instantly.** The IBKR / E*TRADE tabs and the Stock Analysis watchlist show the last view straight away when you
    return (kept for that browser tab, 30 minutes at most) and refresh in the background; if the refresh fails the last view stays.
    The Alpaca trading tabs keep their account / positions / orders for 20 seconds, show an older copy (up to 15 minutes) at once while
    refreshing behind the scenes (the page reloads itself once to pick the new numbers up), read the three Alpaca calls side by side,
    and show the last copy with its time if Alpaca cannot be reached. Sending or cancelling an order and changing keys always start
    fresh. Code: `collector/alpaca_view.py`, `pages/trading.py`, `pages/broker_page.py`, `pages/watchlist.py`.
59. **Extended hours and overnight.** The order tickets (Alpaca, IBKR, E*TRADE) have a **Session** choice. Outside regular hours only
    limit orders that last the day are accepted (the ticket switches to Limit / Today only for you). Alpaca sends `extended_hours`
    (pre-market 4:00-9:30 AM, after-hours 4:00-8:00 PM, overnight 8:00 PM-4:00 AM ET; overnight only for assets Alpaca lists as
    overnight-tradable). E*TRADE sends `marketSession: EXTENDED` (its API has no overnight session, so that option is not offered).
    IBKR sends `outsideRTH` for pre/after-hours and tif `OVT` for the overnight session (this last one is not yet tried on a real
    account: IBKR will refuse it with a message if it is wrong). Pre-market / after-hours **prices** (Yahoo Finance, when there is one)
    show under the last price in the IBKR / E*TRADE positions, in the Alpaca order form's price box and in the Stock Analysis quote.
    Yahoo has no overnight-session prices. The rating hover box now lists one fact per line. Code: `alpaca.clean_order` (`session`),
    `etrade._order_request`, `ibkr._order_body`, `yahoo.get_extended`, `market_data.get_extended`, route `/api/extended`.
60. **Reconnect a bank whose login expired.** When Plaid answers ITEM_LOGIN_REQUIRED (the bank changed its login / MFA, or wants a
    fresh consent), the sync now says so in plain words ("Morgan Stanley needs you to sign in again...") instead of dumping Plaid's
    reply, and Setup flags that bank "Needs sign-in" with a highlighted **Reconnect** button (every linked bank has one). It opens the
    bank's sign-in (Plaid update mode) in a new tab; the Item and its stored token stay the same, and the flag clears once a sync works.
    Until then that bank's balances stay at their last synced values, even if the page shows them as "live". Code:
    `link_item.reconnect_item`, `sync.sync_all`, `/api/plaid-reconnect`, `pages/setup.py`.
61. **Technical terms explained on hover.** On Stock Analysis (watchlist column headings, the quote panel's stats, ranges, rating,
    each rating signal, trend table, MACD line and next earnings) and in the rating hover on the IBKR / E*TRADE positions, terms
    with a dotted underline open a plain-words box: what RSI, MACD and its signal line, moving averages, volume, rating, trend, day and
    52-week range, bid / ask, previous close, earnings date and VWAP mean, and how to read them (and that none of them predicts
    anything). The MACD box also says whether MACD is above or below its signal line and when it last crossed. Code:
    `pages/glossary.py` (the one list of terms), `pages/watchlist.py`, `pages/quote_panel.py`, `pages/position_ratings.py`.
62. **Screener tab (Trading → Screener).** Type a request in plain words ("technology stocks where MACD crossed up in the last 5 days
    and RSI under 40, up or down 5% this week, top 20") and a built-in parser (no Claude / no outside AI) turns it into filters you can
    see and edit: stocks / ETFs, sectors, industries, themes (AI, semiconductors, ...), MACD crossover or above / below signal, RSI range,
    swing (a move of N% or $N over a window, up / down / either, and today's high-to-low range), price, 20 / 50 / 200-day average, near
    52-week high / low, volume vs 20-day average, call/put volume ratio, technical rating. Universe: S&P 500 + big stocks + ~100 ETFs,
    your Plaid holdings, your watchlist, and any tickers you type. Prices come from Alpaca (Yahoo fills gaps); put/call volume from
    E*TRADE option chains (Yahoo fallback) and is computed for the best 60 matches only (button loads it for the rest). Runs as a
    background job with a progress bar; results are sortable with hover explanations and a watchlist ★. Code: `source/screener/`
    (`universe.py`, `filters.py`, `parser.py`, `engine.py`, `jobs.py`, `data/sp500.csv`), `webapp/screener_api.py`,
    `webapp/pages/screener_page.py`, `collector/yahoo.py` (batch bars, option volume), `collector/etrade.py` (`option_volume`).
    Each result row has one Trade ▾ button (like E*TRADE's) whose menu offers Buy and Sell (and, with several accounts, which account): it opens the order form of the account you pick (Alpaca / IBKR / E*TRADE, whichever are
    set up) with the symbol and side filled in (`?symbol=XYZ&side=buy|sell`, now read by `pages/trading.py` and `pages/broker_page.py`);
    nothing is sent until you preview and confirm there.
    "Why it matched" is the last column. Results can be sorted by rating, strongest first (Strong Buy, Buy, Hold, Sell, Strong Sell): click the Rating column, pick "Rating: Strong Buy first" under Sort by, or say "sorted by rating".
    Saved screens: name a screen and save it (up to 20); tick "tell me about new matches" and the app re-checks it once a day while it is
    open, then lists new names in the alerts bell (and as a Mac notification when those are on). Looking at a saved screen clears its
    new matches. Code: `screener/saved.py`, routes `/api/screener/saved/*`, `reporting/alerts.py` (`evaluate` adds `saved.alert_items()`),
    `webapp/dashboard.py` (the daily loop calls `saved.run_due()`). Results can be ticked and added to the watchlist in bulk, downloaded
    as CSV (selected rows or all), and columns can be hidden (remembered in the browser). Rating shows as the same green / amber / red
    pill as the positions tables. "My holdings" also covers what the Alpaca (live), IBKR and E*TRADE tabs last showed
    (`universe.remember_broker_positions`).
    The PyInstaller build bundles `source/screener/data`.
63. **One Trade menu per position** on the Alpaca, IBKR and E*TRADE tabs: the separate Buy and Sell buttons are now one "Trade ▾" button whose
    menu offers Buy and Sell (all shares); expanded tax-lot rows keep their own Sell (the account's lot method decides which lot is sold).
64. (The Portfolio risk card that was briefly on Stock Analysis was removed: the Linked Positions tab's check-up already covers it.)
65. **Order preview safety checks** on all three brokers: size as a share of the account, a buy that would make one stock more than 15% of the
    account, selling more than held or the whole position, a sale below cost with a wash-sale reminder, buying back something sold from the app in
    the last 30 days, extended-hours note, wide bid/ask gap (Alpaca), and a limit price far from the market. Heads-ups only; the size limits still
    do the blocking. Code: `collector/trade_checks.py`, `webapp/trade_context.py`.
66. **Orders tab** (Trading row, after Screener): every real-money order sent from the app across the three brokers, filter by days / broker / side,
    today's total against the daily limit, CSV download. Alpaca statuses are refreshed from Alpaca; IBKR / E*TRADE show the status reported when sent.
    Code: `pages/orders_page.py`, `/api/orders/history` in `trading_api.py`.
67. **Review my holdings** (Positions tab, below the portfolio check-up): one click screens every stock, ETF and fund you own (linked accounts plus
    what the Alpaca, IBKR and E*TRADE tabs last showed, a broker also linked through Plaid counted once) with the screener's readings and lists a
    note per holding, the ones worth a look first: large and stretched / weakening / watch / holding up well / no flags. Rules of thumb: a single stock
    over 15% (fund over 40%) of everything held, RSI over 70 or under 30, Sell / Strong Sell rating, recent bearish MACD cross, a big one-month
    move, a deep drop from the 52-week high, gain since purchase. Prompts, not advice; never places an order. Code: `reporting/holdings_review.py`,
    `pages/holdings_review_card.py`, `/api/holdings/review/*` in `screener_api.py`.
68. **Build self-test**: `run_app.py --selftest` now also loads the screener list (`sp500.csv`), the screener modules and the price libraries
    (pandas, numpy, yfinance, requests, cryptography), so a bundle missing any of them fails the build instead of shipping. The Alpaca, IBKR and
    E*TRADE connections use Python's built-in web calls, so they need no extra package.
69. **Tutorial: one video per tab.** The two long tour videos are replaced by five short narrated ones (Setup, Today, My Plan, Explore, Trading), each with
    chapters. The Tutorial page has a button per video, a chapter list that jumps to a screen, and the matching part of the user guide under the video; the
    full guide stays below. Every tab (including the Trading pages and Orders, which had no "About this page" note) now has a **Watch this video** button that
    opens its video at that page's chapter. Videos and `chapters.json` live in `static/tutorial/` (bundled by the build, which also checks they are there).
    Code: `pages/tutorial.py` (`SECTIONS`, `section_for`, `chapter_link_html`), `explain.page_button_html`, `static/tutorial/*`.
70. **User guide rewritten** (docs/README.md and the in-app guide): Review my holdings, the Trading chapter (Alpaca / IBKR / E*TRADE, Trade menu, safety checks,
    tax lots, Stock Analysis, Screener, Orders), Real-money trading limits, the five-tab layout, and new pictures. The guide marks its parts with
    `<!-- section: name -->` so the Tutorial page can show the part that matches a video. Rebuild it with `tools/video/build_guide.py`.
71. **Fixes found while recording**: (a) the Orders tab stayed on "Loading..." and the Screener never listed its saved screens, because their page scripts called
    `postJSON` before the page shell had defined it; they now start once the page has loaded. (b) On the Alpaca tab the Trade menu closed itself whenever the page
    scrolled; it now follows its button, like the other tabs. (c) One ticker Alpaca cannot take (a fund with digits in its name) made the screener drop Alpaca for
    the whole batch; those tickers now go straight to Yahoo and the rest stay on Alpaca. Tests: `TestPagesWaitForTheShell`, `TestBarsLoading`.
72. **Video tools** (`tools/video/`, not part of the app): `make_tour.py` records a narrated tour of the app on the sample household with made-up Alpaca / IBKR /
    E*TRADE answers (`fakes.py`), `post.py` joins picture and voice and writes the chapter times, `make_shots.py` takes the guide pictures,
    `build_guide.py` builds the in-app guide, `narration.py` holds what Fin says.
73. **Connect to IBKR** (IBKR tab): one button that starts the gateway if it is not running (or finds one already running on another port), opens IBKR's own
    sign-in page, and refreshes the tab by itself until you are signed in. It appears under the "not signed in" message and at the top of the Connect card. New
    route `/api/broker/ibkr/connect` (states connected / signin / starting); it never sees your IBKR password. Tests in `TestGatewayLauncher`.
74. **Alpaca keys rejected**: the Alpaca tab now shows the key form right under "Alpaca rejected the keys" (Enter your Alpaca keys again), so you no longer
    have to press Remove saved keys first. A wrong pair is still refused before it is saved.
75. **IBKR positions show the live price, Change $, Change % and Day's gain.** IBKR's positions list has no day change, so the app now asks the gateway's
    market-data snapshot for each holding (last price, change, change %); Day's gain is the change times the shares. If the snapshot is unavailable the
    holdings still show with IBKR's own price. Tests in `TestIbkr`.
76. **How early could I stop working?** (Explore, under safe spending): reruns the plan's Monte Carlo with only the retirement year changed and finds the earliest year
    (and age, when a birth year is set) that still keeps the chance of lasting at the level picked for safe spending, with the chance for the years around it and
    your saved retirement year marked. Same market paths for every year, so it only rises with later years; bisection keeps it to about 2 seconds. Income lines are not
    changed (a salary ending in a fixed year is not moved) and the card says so. `what_if.find_earliest_retirement`, `/api/earliest-retirement` (also allowed for the
    view-only login), `pages/earliest_card.py`. Tests: `TestEarliestRetirement`. The guide mentions it.
77. **Download PDF** on the plan report. The report page's Save as PDF / Print relied on the browser's print dialog, which came out blank for one person. A new
    **Download PDF** button saves a real PDF file (`/report.pdf`, made by `source/reporting/report_pdf.py` with reportlab, added to requirements.txt) with the same
    five report pages: headings, tables, goals, scenarios, income and tax, assumptions and disclosures, in the report's colors: a tinted summary card with the
    dial, tinted tiles, green / amber / red status words, colored scenario headings, and the charts redrawn from the page's own drawings. **Print** stays beside it. The build self-test checks a PDF can be made, so a build without reportlab stops. Tests: `tests/test_report_pdf.py`.
78. **Report Download did not open in Safari.** The buttons on the top bar and report page are written as a button inside a link, and Safari lets the button swallow the
    click, so the link never opened. One style rule (`a > button { pointer-events: none; }` in the page styles) lets the click reach the link in every browser. This also
    fixes Download PDF, Back to Summary, Sign in to IBKR, the setup wizard buttons and the other buttons written the same way.
79. **Market news** card on the Trading tab (practice and live pages). Headlines about the broader market, not one company: stocks and bonds overall, the Fed and interest
    rates, inflation and jobs, oil, trade and world events, each with a topic label and a topic filter. Alpaca's news feed (broad index funds SPY, QQQ, DIA, IWM, TLT) is used
    when keys are saved, with Yahoo Finance (S&P 500, Dow, Nasdaq, 10-year yield, oil) filling in or taking over, so it also works with no keys. The list is kept for about
    55 minutes and the page asks again **every hour** while it is open; a Refresh button forces a new fetch (at most once a minute); if a refresh fails the last list stays
    with a note. Route `/api/market-news`; code in `source/collector/market_news.py` and `source/webapp/pages/market_news_card.py`. Tests: `tests/test_market_news.py`.
80. **Report accuracy checks** (from a review of a real report). (a) A low-volatility warning under the scenarios table: when the yearly ups and downs assumption is under
    15% it says the U.S. stock market has actually swung about 20% a year since 1928, that a stock-heavy or concentrated portfolio usually swings 15% or more, and shows the
    chance your money lasts re-run at 16%, so a figure like ">99%" is not read as certain. (b) "One thing to watch" no longer calls a later jump "the IRS starts requiring
    withdrawals": it says so only for the first year; when a spouse's required withdrawals begin years after the plan owner's it says that, and a plain step-up otherwise.
    (c) The "Taken from savings" column of the income and tax table now shows only what pays for spending and tax; a required withdrawal bigger than that (for example
    $773k against $294k of spending) is reinvested in the taxable pool by the engine, so a note under the table names the biggest such year and says the tax is figured on the
    whole required withdrawal. Tests: `tests/test_report_checks.py`.
81. **Roth conversions in the drawdown, and why they were small.** (a) Legacy Planning: a "Why so little converted between 62 and 70?" card says, from the engine's own
    numbers, how many of those years have no bracket room and why (your "Start drawing Tax-deferred at age" spending draws, rent and Social Security already fill the cheap
    brackets), and what the same strategy would convert if spending came from Taxable first. New strategy row "Convert up to the 24% bracket only from age 62 to 70, spending
    Taxable first"; the "Try your own" form gains **Start converting at age**. (b) **Include Roth conversions** on the Drawdown tab: choose any Legacy Planning strategy (saved, `/api/drawdown-conversion`,
    or a "Show on Drawdown" button on each Legacy row) and the year-by-year table adds Roth conversion and Conversion tax columns, "Your plan for <year>" says how much to convert, and
    the totals follow. One shared conversion step (`apply_conversion_step`) is used by both tabs so they cannot disagree. Only the Drawdown tab uses the choice; the Summary, report
    and Will my money last? are unchanged. Tests: `tests/test_conversion_drawdown.py`.
82. **Report includes the drawdown table with conversions.** When a Roth conversion strategy is chosen on the Drawdown tab, the plan report's "Income and tax picture" page (and
    the PDF) gains **Withdrawals with Roth conversions**: the strategy name, how much moves to Roth and the conversion tax, the estimated tax with and without conversions, the first
    required withdrawal with and without them, the ending Roth and Tax-deferred balances, and a year-by-year table (spending, taken from savings, required withdrawal, Roth
    conversion, conversion tax, tax on withdrawals; every conversion year plus the milestone years). When no strategy is chosen the report says so and tells you to pick one on the Drawdown tab (it used to add nothing, which looked like the table was missing). The rest of the report still
    shows the plan without conversions. The Drawdown tab and the report share one lookup (`conversion_choice`). Tests: `tests/test_conversion_drawdown.py`.
83. **Report numbers check: healthcare and spending by category.** The report's "Yearly spending, by category" added every row's base amount whatever its years, so Healthcare showed
    only $14,110 (two Medicare rows that have not started and are in 2026 dollars) while a $30,000 "Medical Insurance" row sat under Insurance. It now shows spending in the first
    retirement year and ten and twenty years later: each row counts only in the years it applies, grown by inflation, in the report's dollar basis, with a Total that matches the income
    table's Spending, and every health-care row (medical, Medicare, dental, ACA...) grouped as Healthcare. New data check: a hand-entered health insurance row that keeps running after the
    planner's Medicare premiums start is flagged as counted twice, with the extra dollars. Tests: `tests/test_report_checks.py`.
84. **Report check follow-ups.** The Medicare double-count warning now compares a row that names one person (say "medical-Anupama") with that person's Medicare start, not the earliest
    start of either of you, so splitting a private plan per person clears the warning once each row ends before its owner's Medicare begins. The 16% volatility re-run reads "is still
    >99%" instead of "(instead of >99%)" when the two figures display the same. Tests: `tests/test_report_checks.py`.
85. **Screener: the option-volume step shows progress, can be cancelled and has a time limit.** With a put/call filter the screen read up to 60 option chains one at a time
    (E*TRADE: up to four calls each) with a full progress bar, no count and a Cancel that did nothing, so it looked stuck for minutes. It now counts names as it goes
    ("Reading option volume 24 of 60"), checks Cancel between names, gives E*TRADE at most half of a 60-second budget before Yahoo takes the rest, and stops at the budget; names not
    read are left out and the summary says how many. Tests: `tests/test_screener.py`.
86. **Explore: choose the market model.** A "Market model" box above the fan chart picks how the simulation runs, and the chart, the four tiles and the year table follow it:
    *Random markets at your growth rate* (the default, as before), *Real S&P 500 history, resampled* (your growth rate is not used), or one of four real crashes (Great Depression,
    Dot-com, Global Financial Crisis, 1970s stagflation): the first five years of every simulated future replay that crash's real returns, then it grows at your own Expected
    yearly growth % with your ups and downs. The choice is remembered (`simulation_model` in the settings table, `/api/simulation-model`) and only the Explore page uses it; the
    Today tab and the report still use random markets, and the page says so. `run_simulation(..., forced_returns=[...])` does the replay and is part of the result cache key.
    Tests: `tests/test_simulation_model.py`.
