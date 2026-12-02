# Trading-Bot

## TradeVisorAI TradingView indicator

- Pine Script: [`tradevisorai/TradeVisorAI_GG33.pine`](tradevisorai/TradeVisorAI_GG33.pine)
- TradingView setup and alert guide: [`tradevisorai/SETUP.md`](tradevisorai/SETUP.md)
- Webhook storage guide for Make/Zapier → Google Sheets: [`tradevisorai/AUTOMATION_SETUP.md`](tradevisorai/AUTOMATION_SETUP.md)
- Google Sheets column template: [`tradevisorai/backtest_log_template.csv`](tradevisorai/backtest_log_template.csv)
- GG33 date calculator and tests: [`tradevisorai/gg33.py`](tradevisorai/gg33.py), [`tradevisorai/test_gg33.py`](tradevisorai/test_gg33.py)

This is an independent Pine Script overlay for all TradingView symbols classified as non-crypto. It adds completed-candle higher-timeframe checks, a default balanced chart-trend/ADX gate with an optional stricter HTF-majority mode, transparent confluence scoring, Conservative / Standard / Responsive sensitivity, and an on-chart confirmed-cue out-of-sample comparison against an unfiltered baseline. Confirmed-close alerts remain the default; optional once-per-bar Fast intrabar alerts may repaint. Alerts are available through dynamic `alert()` calls or separate BUY/SELL/EXIT `alertcondition()` events. Structured JSON keeps its existing 32-field schema for webhook automations. The OOS tick ledger is descriptive—not cost-aware, not a probability, and not a guarantee of improved performance. It does not reproduce TradeVisorAI's private engine or claim its advertised accuracy/latency. Pine cannot write directly to a database; structured live alerts require your own webhook receiver. See `tradevisorai/SETUP.md` for verification guidance and limitations.
