# Store TradeVisorAI alerts with Make or Zapier

The Pine indicator's dynamic `alert()` route can send events in the existing Structured JSON format. Make or Zapier can receive new events and append them to Google Sheets, Airtable, or another supported destination. Choose **Any alert() function call** for this route; the separate static `TradeVisorAI BUY/SELL/EXIT` alert conditions do not carry the 32-field JSON payload. **Confirmed bar close is the default.** An optional **Fast intrabar (may repaint)** timing mode sends earlier, but the condition may change or disappear before the candle closes; it is not equivalent to a confirmed historical result.

**Selected destination:** Google Sheets. **Recommended route:** [Make.com](https://www.make.com/) → Google Sheets; Zapier → Google Sheets is an alternative. This is an external automation, not a direct Pine-to-Drive connection. Use the header row in [`backtest_log_template.csv`](backtest_log_template.csv). You create and control the receiving automation and destination account.

## What is sent

In the indicator settings, set **Alerts & Delivery → Dynamic alert payload** to **Structured JSON**. Each new live event contains the original **32 fields**, with the same names, order, and types as the CSV template and Google Sheet `Alert Log`:

- Event (`BUY`, `SELL`, reversal, `EXIT_LONG`, or `EXIT_SHORT`), symbol, close time, and price.
- Confluence score, Universal Day number/color/date, trend, RSI/ADX, market-condition text, Life Path 3 note, and MTF bull/bear votes.
- The current loaded-chart outcome summary: closed trades, wins, losses, breakevens, long/short outcome counts, historical win share, net ticks, profit factor, and the most recently closed trade result.

The 32-column schema is unchanged; sensitivity preset, regime-filter settings, and the on-chart OOS comparison are **not** extra JSON fields. `time_close` is the chart bar's closing timestamp in Unix epoch milliseconds. In Fast intrabar mode the webhook may arrive before that timestamp, and `price` reflects the value when the alert condition fired. The payload does not contain a separate actual-receipt-time field. Some historical-summary values can be JSON `null` until enough data exists.

## Before connecting a webhook

TradingView custom webhook alerts require the **Pro plan or a higher/current plan tier with webhook access**. Plan names and entitlements can change, so verify that Webhook URL delivery is included in your account. If TradingView does not show a **Webhook URL** field, use app/email alerts or a plan that supports webhooks.

The webhook URL is private: paste it in the TradingView alert's **Webhook URL** field. **Never add a Make/Zapier URL to the Pine source or to this guide.** Create and test the receiver before enabling the live alert.

## Make.com → Google Sheets

1. In Make, create a scenario and add **Webhooks → Custom webhook** as the trigger. Create a webhook and copy its unique URL.
2. Create or open a spreadsheet and add the header row from [`backtest_log_template.csv`](backtest_log_template.csv) to the `Alert Log` tab. The field list is also shown below.
3. Add **Google Sheets → Add a Row** after the webhook module, select your spreadsheet and worksheet, then map each received JSON property to its matching column. Map numeric fields to numeric columns; preserve `null` where the receiver supports it or leave the corresponding cell blank.
4. Run the scenario once so Make listens for a sample payload. If no signal is available for a live test, use the receiver's test tools; do not expect TradingView to replay historical bars.
5. In TradingView, add the indicator to **any non-crypto chart** and set **Alerts & Delivery → Dynamic alert payload** to **Structured JSON**. Choose **Confirmed bar close** for the default non-repainting behavior, or **Fast intrabar (may repaint)** if earlier alerts are worth the repaint risk. Create an alert for **Any alert() function call** (do not choose one of the static per-event alert conditions for this JSON flow) and paste the Make URL into TradingView's **Webhook URL** field.
6. Save and enable both the TradingView alert and the Make scenario. The next qualifying live event will be sent using the selected timing mode. TradingView alerts keep a snapshot of their settings; recreate the alert after changing the indicator, inputs, or timing mode.

## Zapier → Google Sheets or Airtable

1. Create a Zap with **Webhooks by Zapier → Catch Hook** as the trigger and copy the generated URL.
2. Create the destination action: for example, **Google Sheets → Create Spreadsheet Row** or **Airtable → Create Record**.
3. Map the captured JSON properties to the destination columns/fields.
4. In TradingView, choose **Structured JSON** and the desired alert timing, create an alert for **Any alert() function call** (not the static per-event alert conditions), and paste the Catch Hook URL into the webhook field.
5. Test and turn on the Zap. It will log future events after the alert is active. Recreate the TradingView alert if you later change its settings.

## Existing 32-field column order

Use the CSV template as the source of truth. The exact order is:

`event`, `symbol`, `time_close`, `price`, `score`, `universal_day`, `day_color`, `day_date`, `trend`, `rsi`, `adx`, `market_conditions`, `lp3_note`, `mtf_bull`, `mtf_bear`, `closed_trades`, `wins`, `losses`, `breakeven`, `long_trades`, `long_wins`, `long_losses`, `long_breakeven`, `short_trades`, `short_wins`, `short_losses`, `short_breakeven`, `historical_win_share`, `net_ticks`, `profit_factor`, `last_closed_ticks`, `last_outcome`.

## Important limits

- TradingView alerts do **not** run over old historical bars. Make/Zapier receives new alert events only after the alert is created and enabled.
- The on-chart **Historical Outcomes** table computes W/L/BE for confirmed signal cues from the selected start date and the chart history TradingView has loaded. Structured JSON sends a snapshot of those cumulative totals with each later live event; it does not export every past trade as a row.
- Historical outcomes remain confirmed-only in both timing modes. A Fast intrabar-only signal may reach the webhook but disappear before close and will not count as a completed historical cue. Use confirmed-close alerts when you need live events to match the indicator's confirmed historical outcomes.
- The ledger uses entry/exit closes and raw ticks. It is not a TradingView Strategy Tester report and excludes fees, spread, slippage, fills, and account sizing. Historical W/L describes past signals; it cannot determine whether the next signal will win or lose.
- Pine does not write directly to a spreadsheet, Drive, or database. The automation service is the receiver/storage layer. Keep its webhook URL private; anyone who has the URL may be able to send data to the automation.
- The structured event includes a cumulative outcome summary. If your automation should store only one row per unique signal, use `symbol + time_close + event` as a duplicate-check key where the destination supports it. In Fast mode, one alert per bar is enforced by the script, but the scheduled `time_close` may be later than the actual alert delivery.
- This is an informational indicator only; it does not place orders or promise performance. Validate all mapped fields with a test event before relying on the automation.
