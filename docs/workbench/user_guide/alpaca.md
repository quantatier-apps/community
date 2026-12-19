<sub>[Quanta Workbench Community](../README.md) / [User Guide](README.md) / [Historical Market Data](../data/README.md)</sub>

# Download one-minute stock bars from Alpaca

This example uses an Alpaca paper account to download one-minute Apple (`AAPL`) bars from IEX for 9 January 2026. No deposit or order is required.

> **Setup preview** · Community 0.1.12 does not include the Alpaca connector. These steps describe the development version and have not been tested with a real account. For 0.1.12, [import a CSV](README.md#1-download-the-data) without a key.

## 1. Get your Alpaca paper keys

1. [Sign up with Alpaca](https://app.alpaca.markets/signup) or sign in. A [Paper Only account](https://docs.alpaca.markets/us/docs/paper-trading) is enough for this example.
2. In the [Alpaca dashboard](https://app.alpaca.markets/brokerage/dashboard/overview), switch to **Paper Trading**. Under **API Keys**, use your existing paper key pair if you have it. Otherwise, [generate a key pair](https://docs.alpaca.markets/us/docs/getting-started-with-alpaca-market-data).
3. Save both the **API Key** (Key ID) and **Secret Key** in a password manager. Alpaca [shows the secret only once](https://alpaca.markets/learn/api-key-security-best-practices-for-alpaca-builders). Use the pair from the same paper account. Keep live credentials out of this example.

**Bring Your Own Key (BYOK)** · Workbench uses your keys to request bars directly from Alpaca and saves them in your local database. Quantatier never needs a copy of your keys. Keep both values out of screenshots and support messages.

## 2. Fill in Workbench Settings

Open **Quanta → Settings… → Datafeed**. Enter the provider name first. Changing it clears the password box.

| Field | What to enter |
| --- | --- |
| `datafeed.name` | `alpaca` in lowercase |
| `datafeed.username` | The paper **API Key ID**. Leave your email address out of this field. |
| `datafeed.password` | The matching paper **Secret Key**. Keep your website password private. |

Choose **Save**, then quit and reopen Workbench to load Alpaca. You can leave trading gateways disconnected. The first download checks your access.

<details>
<summary>Change or remove the saved keys</summary>

Workbench saves the Key ID in ordinary local settings and the Secret Key in local secret storage for Alpaca. Leaving the password field blank keeps the saved secret. When you replace a pair, update both fields together.

To remove both local values, keep `alpaca` selected, clear `datafeed.username`, tick **Remove saved password** and choose **Save**. This leaves the keys active at Alpaca. If they were exposed, regenerate them in the paper dashboard and update any other tools using that pair.

</details>

## 3. Download one-minute bars

Open **Quanta → Welcome → Import Market Data**. In **Data Manager**, check that **Data supplier** shows `alpaca`.

> Check **Data Inventory** first. A download replaces existing `AAPL.NASDAQ` one-minute bars with matching timestamps, even if they came from another feed.

Choose **Download Bars** and enter these values.

| Symbol | Exchange | Interval | Start date | End date |
| --- | --- | --- | --- | --- |
| `AAPL` | `NASDAQ` | `1 minute` | `2026-01-09` | `2026-01-09` |

Check **Data time zone** before submitting. For `America/New_York` or `UTC`, use the dates above. For `Asia/Shanghai`, set **End date** to `2026-01-10`. The regular session runs from 22:30 on Friday to 05:00 on Saturday in Shanghai. [How Workbench reads dates](../technical_reference/time_zones_and_trading_days.md)

Select **Download Bars**. Workbench includes both dates. Leaving **End date** blank requests data through now.

## 4. Check the saved bars

When the downloaded bar count appears, choose **Close**. Expand **Data Inventory → 1 minute → NASDAQ** and select **AAPL.NASDAQ**. Under **Historical Bars**, enter the same dates and choose **View Bars**.

In the Terminal, check the timestamps, prices and volume around the 09:30 New York open (22:30 in Shanghai). `NASDAQ` identifies where Apple is listed. The connector requests unadjusted trades from **IEX**, a single exchange. Volume and bar counts can differ from a [consolidated US market feed](https://docs.alpaca.markets/us/docs/market-data-faq).

<details>
<summary>No bars downloaded?</summary>

Check **Logs** for the Data Manager message. If the supplier is unavailable, confirm that your build includes Alpaca before trying a different key.

- **401** · Check both fields against the same paper key pair. If you replaced the keys, update both values.
- **403** · Check your [market data access](https://docs.alpaca.markets/us/docs/about-market-data-api) and retry a completed trading day.
- **No rows** · Check the date range and data time zone. A weekend or a period with no eligible trades can return no bars.

</details>

<sub>[Alpaca key guide](https://alpaca.markets/learn/api-key-security-best-practices-for-alpaca-builders) · [Massive setup](massive.md) · [Time zones and trading days](../technical_reference/time_zones_and_trading_days.md)</sub>
