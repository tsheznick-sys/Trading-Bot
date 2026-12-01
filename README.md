# Trading-Bot

## TradeVisorAI TradingView indicator

- Pine Script: [`tradevisorai/TradeVisorAI_GG33.pine`](tradevisorai/TradeVisorAI_GG33.pine)
- TradingView setup and alert guide: [`tradevisorai/SETUP.md`](tradevisorai/SETUP.md)
- Webhook storage guide for Make/Zapier → Google Sheets: [`tradevisorai/AUTOMATION_SETUP.md`](tradevisorai/AUTOMATION_SETUP.md)
- Google Sheets column template: [`tradevisorai/backtest_log_template.csv`](tradevisorai/backtest_log_template.csv)
- GG33 date calculator and tests: [`tradevisorai/gg33.py`](tradevisorai/gg33.py), [`tradevisorai/test_gg33.py`](tradevisorai/test_gg33.py)

This is an independent Pine Script overlay for all TradingView symbols classified as non-crypto. It adds three completed-candle higher-timeframe checks, transparent confluence scoring, configurable Conservative / Standard / Responsive sensitivity (Standard retains the 70 trigger and 5-bar cooldown), technical exit cues, confirmed-close alerts by default, optional once-per-bar Fast intrabar alerts that may repaint, a historical W/L outcome table, and the requested GG33 filter. Structured JSON keeps its existing 32-field schema for webhook automations. It does not reproduce TradeVisorAI's private engine or claim its advertised accuracy/latency; the score is not a win probability. Pine cannot write directly to a database; structured live alerts require your own webhook receiver. See `tradevisorai/SETUP.md` for installation, alert timing, and limitations.
