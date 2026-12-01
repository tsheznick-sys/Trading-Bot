# TradeVisorAI — GG33 Timing Filter

An independent Pine Script v6 TradingView overlay with BUY/SELL entry and reversal cues, technical EXIT cues, a directional EMA/ATR channel, three configurable higher-timeframe checks, prior-day/prior-week levels, daily pivots, confluence scoring, market-condition context, and the requested GG33 Universal Day soft filter. **Any TradingView symbol classified as non-crypto is allowed**; crypto symbols are excluded. The default signal and alert mode is confirmed bar close. An optional Fast intrabar alert mode is available with repaint risk. This is not affiliated with TradevisorAI/Tradevisor.ai and does not reproduce its private engine or substantiate its advertised performance claims.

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

- **BUY / SELL entries and reversals:** a confluence-threshold transition must pass the active cooldown. In the default mode it is confirmed at bar close. Reversal labels also name the cue being exited.
- **Technical EXIT cues:** while the indicator's signal state is long/short, an opposing confluence event or a close across the EMA midline with opposite MACD histogram can emit EXIT LONG/EXIT SHORT. This is an indicator-side state, not a record of your account position; it does not place orders or define stops/targets.
- **Trend channel:** fast EMA plus/minus ATR multiple; the fill follows the combined trend direction.
- **Multi-timeframe context:** three configurable timeframes (default 4H, 1D, 1W). Only timeframes higher than the chart are counted, and only their previous completed candles are used. Thus a 15-minute or 1-hour chart gets all three defaults; a 4-hour chart uses 1D and 1W; a daily chart uses 1W.
- **Confluence inputs:** chart EMA position/slope, MTF EMA votes, DMI/ADX, RSI, MACD, Stochastic, CCI, Donchian range break, VWAP (EMA fallback when unavailable), ATR channel/expansion, and relative volume (range fallback if volume is unavailable). Activity strengthens the current trend direction rather than adding bullish bias by itself.
- **Market conditions:** a qualitative ATR range and ADX trend-strength label; not a capital-risk score, trade size, or money-management instruction.
- **Horizontal levels:** prior-day high/low (PDH/PDL), prior-week high/low (PWH/PWL), daily Pivot, R1 and S1.
- **Dashboard:** Universal Day/color/date, trend/MTF votes, confluence score and active trigger/cooldown preset, signal state and last event, channel position, key levels, market conditions, non-crypto status, GG33 strength, and alert timing.
- **Historical outcome table:** closed cue counts for wins/losses/breakeven overall and separately for long/short, historical win share, cumulative net ticks, and gross-tick profit factor. Its default start date is 2020-01-01 and can be changed under **Historical Signal Outcomes**. Only confirmed cues count, including when Fast intrabar alerts are selected.

The **confluence score is a technical indicator scale, not a win probability, expected return, or accuracy percentage**. The website publicly describes features such as multi-timeframe analysis, confidence scoring, and a 200+ indicator scan. This script implements a transparent, smaller set of Pine calculations; it cannot validate or duplicate the site's private engine, data, advertised accuracy, or alert-speed claims. See [TradevisorAI's public page](https://tradevisorai.com/) for its own current descriptions.

The historical outcome table uses the script's own confirmed-close BUY/SELL/EXIT cues: entry is recorded at the signal close; a cue is closed at the opposing reversal or technical EXIT close. It counts the resulting signed price movement in **ticks**, not a percentage return. It does not model commissions, spread, slippage, or order fills, and any still-open cue is excluded from closed-trade totals. Results depend on the chart's symbol, timeframe, selected start date, and bars TradingView has loaded. Treat the W/L table as a descriptive historical sample—not a prediction that the next trade will win or lose, and not a substitute for Strategy Tester or independent validation.

## GG33 rules implemented

The calendar date uses the **Calendar timezone for Universal Day** setting (default `Africa/Nairobi`; choose `Etc/UTC` or another IANA timezone if preferred). The indicator sums all digits in the zero-padded `YYYYMMDD` calendar date and reduces the sum while preserving 11/22/33.

- **Green:** Universal Day 3 or 8, calendar day 28, or Master Day 11/22/33. A Green day lowers the confluence trigger slightly and uses full-strength labels.
- **Red:** Universal Day 7. By default, the trigger is raised and labels are muted for caution.
- **Neutral:** all other days; standard trigger and appearance.
- **Overlap precedence:** if the date is calendar 28 and the Universal Day is 7, Red takes precedence over calendar-28 Green.
- **Life Path 3 (04/09/2006):** Universal Day 3 receives a small additional threshold preference and an LP3 label marker, reflecting the requested expression/deal-flow emphasis. The dashboard and dynamic alerts finish with a clarity/deal-flow process note.

These numerology settings reproduce the requested timing convention; they are not evidence that a date predicts market direction. You can disable Red-day muting or the Life Path 3 emphasis in **Settings → GG33 Universal Day Filter**.

## Suggested first test and limitations

Start with the defaults on a 15-minute or 1-hour chart, then review the same configuration on each intended non-crypto market. The default MTF checks are 4H, 1D, and 1W, and only completed candles strictly higher than the chart are counted. Compare sensitivity presets on the same symbol, timeframe, session, and data feed before deciding which presentation is useful. Sessions, tick sizes, volume availability, and symbol metadata can differ across providers; volume has a range-based fallback, and outcomes are reported in the symbol's ticks.

This is an indicator, not a TradingView `strategy()` backtest. Signals are not guaranteed to be profitable or accurate. Validate the script on the exact broker feed and timeframe you plan to monitor. The indicator does not contain position sizing, stop-loss/take-profit management, account-risk rules, or order placement. The entry/exit state is informational only.

## GG33 calculator and tests

A small Python mirror is provided for checking dates independently of the chart:

```bash
cd tradevisorai
python3 gg33.py --date 2026-12-01
python3 -m unittest test_gg33 -v
```

The tests pin representative Neutral, Green, Red, Master Day, calendar-28 precedence, and Life Path 3 cases. For 2026-12-01 (UTC), the calculator returns **Universal Day 5 — Neutral**.
