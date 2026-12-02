# TradeVisorAI — GG33 Timing Filter

An independent Pine Script v6 TradingView overlay with BUY/SELL entry and reversal cues, technical EXIT cues, a directional EMA/ATR channel, three configurable completed-candle higher-timeframe checks, a default strict trend/ADX/HTF-majority entry gate, prior-day/prior-week levels, daily pivots, confluence scoring, market-condition context, and the requested GG33 Universal Day soft filter. **Any TradingView symbol classified as non-crypto is allowed**; crypto symbols are excluded. Confirmed bar close remains the default. Optional Fast intrabar alerts may repaint. A new on-chart out-of-sample panel compares regime-gated cues with an independently tracked unfiltered baseline using confirmed close-to-close ticks; this is a diagnostic, not proof of future accuracy or a cost-aware strategy backtest. This is not affiliated with TradevisorAI/Tradevisor.ai and does not reproduce its private engine or substantiate its advertised performance claims.

## Add it to TradingView

1. Open a chart for any **non-crypto** TradingView market you want to monitor. The script uses TradingView's `syminfo.type == "crypto"` classification as its crypto exclusion; it does not maintain a ticker allowlist or block other asset classes by ticker text.
2. Open **Pine Editor** at the bottom of TradingView.
3. Open `TradeVisorAI_GG33.pine` from this folder, select and copy the entire file, then paste it into Pine Editor.
4. Select **Save** and give the script a name, then select **Add to chart**.
5. On crypto symbols, the indicator shows a notice and suppresses signals. Non-crypto symbols are not shown as unsupported based on their ticker name.

## Signal sensitivity

Open **Settings → Signals & Confluence → Signal sensitivity** and choose one of the bounded presets:

| Preset | Trigger offset | Cooldown offset | At the existing base defaults |
|---|---:|---:|---|
| Conservative | +5 points | +3 bars | 75 trigger, 8-bar cooldown |
| Standard | unchanged | unchanged | **70 trigger, 5-bar cooldown** |
| Responsive | −5 points | −3 bars | 65 trigger, 2-bar cooldown |

The base trigger input is bounded to 55–90 and the base cooldown to 1–100 bars. Preset-adjusted base values stay within those bounds. Existing GG33 Green/Red/LP3 adjustments are applied to the trigger afterward, so the dashboard's final trigger can differ from the preset's base trigger. Higher responsiveness can change signal frequency; it is not a claim of better results.

## Regime filter and accuracy checks

The default **Entry regime filter → Strict trend + HTF majority** is deliberately selective. A BUY must pass the existing confluence trigger and directional trend, the chart-timeframe trend must be up, chart ADX must be at least the configurable **Minimum ADX for trend entries** (default 22), and a strict majority of the available completed higher-timeframe votes must be bullish. SELL uses the inverse. If none of the configured confirmation timeframes is higher than the chart or has enough data, the gate falls back to chart trend plus ADX; the dashboard shows that condition. No current/incomplete HTF candle is used. The other modes—**Trend + ADX only** and **Off (baseline check)**—are for controlled comparisons; the original score itself still includes configured MTF contributions.

The bottom-right **OOS CHECK** table compares the selected gate with a parallel **unfiltered baseline**. Both use the same score threshold, GG33 adjustment, cooldown, cue-to-cue reversal/exit rules, bar closes, symbol tick size, and chart history; the regime gate is the intended difference. **Out-of-sample start (UTC)** defaults to 2025-01-01; choose or confirm it before inspecting outcomes. Only trades entered and closed on/after that date (and after **Count signal cues from**) enter the OOS comparison. It reports closed-cue count, expectancy per cue in raw ticks, cumulative realized drawdown in ticks, net ticks, and separate BUY/SELL W/L/BE and expectancy. A sample under 30 closed cues is marked low-sample as a practical caution, not a statistical guarantee.

For a fair test, use earlier data to choose settings, freeze them, and evaluate the later OOS window once; do not repeatedly change the ADX floor, date split, or filters to maximize that same window. Also test a different symbol/timeframe and trend/range conditions. If the regime-gated variant does not improve OOS expectancy and drawdown with a usable sample, keep the baseline or reject the change. A green result in this table is **not** a promise of live accuracy: this is a cue ledger, not a `strategy()` backtest, and it excludes commissions, spread, slippage, fills, sizing, and account risk. Use TradingView Strategy Tester or an independent cost-aware test before relying on any edge.

## Alerts

1. Set **Alerts & Delivery → Alert timing** before creating the TradingView alert:
   - **Confirmed bar close** (default): cues and alerts are evaluated on completed chart candles. Completed higher-timeframe values are used.
   - **Fast intrabar (may repaint)**: permits a realtime alert before the chart candle closes and uses TradingView's once-per-bar frequency, so this script sends **at most one alert per chart bar**. An intrabar condition, label, or direction can change or disappear before the candle closes. It is not equivalent to a confirmed historical outcome; the outcome ledger always counts confirmed cues only.
2. Choose **Alerts & Delivery → Dynamic alert payload**:
   - **Plain text** for TradingView app push/email or a plain-text receiver.
   - **Discord JSON** for a Discord incoming webhook; enter its URL in TradingView's alert settings.
   - **Structured JSON** for Make, Zapier, or another receiver. Its existing 32 fields, order, and types are unchanged for Google Sheets compatibility.
3. Select **Create alert**, choose this indicator, then choose **Any alert() function call**. Enable the TradingView delivery methods you want. For a webhook, paste the receiver URL into TradingView's **Webhook URL** field—never into Pine.
4. Save the alert. TradingView alerts keep a snapshot of the script and its settings, so delete and recreate the alert after changing the indicator, timing mode, or inputs.

TradingView custom webhook delivery requires an account/plan with webhook-alert access (commonly Pro or higher; verify the current plan's entitlements). If the Webhook URL field is not available, use TradingView app/email alerts or an account plan that includes webhooks. Pine cannot write directly to Google Drive, a database, or a file. To persist structured events externally, you must supply a webhook receiver/automation. TradingView does not replay old historical bars through alerts; only new events after the alert is active are delivered. See [`AUTOMATION_SETUP.md`](AUTOMATION_SETUP.md) for Make/Zapier → Sheets/Airtable steps. TradingView, the broker feed, device push services, and network conditions control delivery speed; no sub-second delivery is promised.

The Structured JSON schema remains exactly the existing 32 fields, in the CSV template's order. In Fast intrabar mode, `price` reflects the value when the alert condition fires, while `time_close` remains the chart bar's closing timestamp; the alert can therefore arrive before that timestamp. Do not interpret `time_close` as the actual webhook receipt time.

## What the chart shows

- **BUY / SELL entries and reversals:** a confluence-threshold transition must pass the active cooldown and selected regime gate. The default Strict mode requires local chart trend + ADX and majority agreement from available completed higher timeframes. In the default alert mode, cues are confirmed at bar close. Reversal labels also name the cue being exited.
- **Technical EXIT cues:** while the indicator's signal state is long/short, an opposing confluence event or a close across the EMA midline with opposite MACD histogram can emit EXIT LONG/EXIT SHORT. This is an indicator-side state, not a record of your account position; it does not place orders or define stops/targets.
- **Trend channel:** fast EMA plus/minus ATR multiple; the fill follows the combined trend direction.
- **Multi-timeframe context:** three configurable timeframes (default 4H, 1D, 1W). Only timeframes higher than the chart are counted, and only their previous completed candles are used. Thus a 15-minute or 1-hour chart gets all three defaults; a 4-hour chart uses 1D and 1W; a daily chart uses 1W.
- **Confluence inputs:** chart EMA position/slope, MTF EMA votes, DMI/ADX, RSI, MACD, Stochastic, CCI, Donchian range break, VWAP (EMA fallback when unavailable), ATR channel/expansion, and relative volume (range fallback if volume is unavailable). Activity strengthens the current trend direction rather than adding bullish bias by itself.
- **Market conditions:** a qualitative ATR range and ADX trend-strength label; not a capital-risk score, trade size, or money-management instruction.
- **Horizontal levels:** prior-day high/low (PDH/PDL), prior-week high/low (PWH/PWL), daily Pivot, R1 and S1.
- **Dashboard:** Universal Day/color/date, trend/MTF votes, confluence score and active trigger/cooldown preset, regime gate mode/local ADX/HTF votes, signal state and last event, channel position, key levels, market conditions, non-crypto status, GG33 strength, and alert timing.
- **OOS comparison table:** regime-filtered candidate vs. unfiltered baseline, with expectancy, realized drawdown, net ticks, sample size, and separate BUY/SELL cue outcomes on confirmed bars. Its OOS date is configurable; the full-history summary starts at 2020-01-01 by default. The table is descriptive and cost-free, not a forecast.

The **confluence score is a technical indicator scale, not a win probability, expected return, or accuracy percentage**. The website publicly describes features such as multi-timeframe analysis, confidence scoring, and a 200+ indicator scan. This script implements a transparent, smaller set of Pine calculations; it cannot validate or duplicate the site's private engine, data, advertised accuracy, or alert-speed claims. See [TradevisorAI's public page](https://tradevisorai.com/) for its own current descriptions.

The full-history outcome summary uses the active indicator's confirmed BUY/SELL/EXIT cues: entry is recorded at the signal close; a cue is closed at the opposing reversal or technical EXIT close. The OOS panel separately runs confirmed candidate and unfiltered-baseline cue states. Both count signed price movement in **ticks**, not a percentage return. Maximum drawdown is calculated from realized trade-to-trade cumulative ticks and does not include intrabar/adverse movement. Neither ledger models commissions, spread, slippage, order fills, sizing, or margin; any still-open cue is excluded. Results depend on chart symbol, timeframe, selected dates, and loaded bars. Treat the display as a descriptive sample—not a prediction or live-trading recommendation.

## GG33 rules implemented

The calendar date uses the **Calendar timezone for Universal Day** setting (default `Africa/Nairobi`; choose `Etc/UTC` or another IANA timezone if preferred). The indicator sums all digits in the zero-padded `YYYYMMDD` calendar date and reduces the sum while preserving 11/22/33.

- **Green:** Universal Day 3 or 8, calendar day 28, or Master Day 11/22/33. A Green day lowers the confluence trigger slightly and uses full-strength labels.
- **Red:** Universal Day 7. By default, the trigger is raised and labels are muted for caution.
- **Neutral:** all other days; standard trigger and appearance.
- **Overlap precedence:** if the date is calendar 28 and the Universal Day is 7, Red takes precedence over calendar-28 Green.
- **Life Path 3 (04/09/2006):** Universal Day 3 receives a small additional threshold preference and an LP3 label marker, reflecting the requested expression/deal-flow emphasis. The dashboard and dynamic alerts finish with a clarity/deal-flow process note.

These numerology settings reproduce the requested timing convention; they are not evidence that a date predicts market direction. You can disable Red-day muting or the Life Path 3 emphasis in **Settings → GG33 Universal Day Filter**.

## Suggested first test and limitations

Start with the default **Strict trend + HTF majority** gate on a 15-minute or 1-hour chart. Keep the default 4H/1D/1W confirmation set; only completed candles strictly higher than the chart count. Set the OOS start before reviewing the table, compare **REGIME FILTERED · OOS** with **UNFILTERED BASE · OOS**, and check BUY and SELL rows separately. Keep the same chart feed, timeframe, session, threshold, cooldown, and date split for both; first adjust settings only on earlier training data. Retest on another non-crypto market and a different period. Sessions, tick sizes, volume availability, and symbol metadata vary across feeds; the OOS table reports raw ticks and cannot subtract realistic trading costs.

This is an indicator, not a TradingView `strategy()` backtest. Signals are not guaranteed to be profitable or accurate. Validate the script on the exact broker feed and timeframe you plan to monitor. The indicator does not contain position sizing, stop-loss/take-profit management, account-risk rules, or order placement. The entry/exit state is informational only.

## GG33 calculator and tests

A small Python mirror is provided for checking dates independently of the chart:

```bash
cd tradevisorai
python3 gg33.py --date 2026-12-01
python3 -m unittest test_gg33 -v
```

The tests pin representative Neutral, Green, Red, Master Day, calendar-28 precedence, and Life Path 3 cases. For 2026-12-01 (UTC), the calculator returns **Universal Day 5 — Neutral**.
