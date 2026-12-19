<sub>[Quanta Workbench Community](../README.md) / [User Guide](README.md) / [Historical Market Data](../data/README.md)</sub>

# Download daily stock bars from Massive

This example covers five daily bars for Apple (`AAPL`) from 5 to 9 January 2026. You’ll check the dates and closing prices in Data Manager.

> **Setup preview** · Community 0.1.12 does not include the Massive connector. These steps describe the development version and have not been tested with a real account. For 0.1.12, [import a CSV](README.md#1-download-the-data) without a key.

## 1. Get your Massive API key

1. [Create a Massive account](https://massive.com/dashboard/signup) or sign in. Check that your [Stocks plan](https://massive.com/pricing) covers the dates you want.
2. Open [Dashboard → API Keys](https://massive.com/dashboard/keys) and copy your **API key**. Keep it private.

**Bring Your Own Key (BYOK)** · Workbench uses your key to request bars directly from Massive and saves them in your local database. Quantatier never needs a copy of your key. Keep it out of screenshots and support messages.

## 2. Fill in Workbench Settings

Open **Quanta → Settings… → Datafeed**. Enter the provider name first. Changing it clears the password box.

| Field | What to enter |
| --- | --- |
| `datafeed.name` | `massive` in lowercase |
| `datafeed.username` | Leave blank. Clear any previous provider’s username. |
| `datafeed.password` | Paste the **Massive API key**. Keep your website password private. |

Choose **Save**, then quit and reopen Workbench to load Massive. You can leave trading gateways disconnected. The first download checks your access.

<details>
<summary>Change or remove the saved key</summary>

Workbench stores the API key in its local secret storage for Massive. Leaving the password field blank keeps the saved key. To replace it, paste the new key and save. To remove the local copy, leave `massive` selected, tick **Remove saved password** and choose **Save**. If a key was exposed, replace it in your Massive account as well.

</details>

## 3. Download five daily bars

Open **Quanta → Welcome → Import Market Data**. In **Data Manager**, check that **Data supplier** shows `massive`.

> Check **Data Inventory** first. A download replaces any existing daily bars for `AAPL.NASDAQ` on the same dates, even if you obtained them from another provider.

Choose **Download Bars** and enter these values.

| Symbol | Exchange | Interval | Start date | End date |
| --- | --- | --- | --- | --- |
| `AAPL` | `NASDAQ` | `1 day` | `2026-01-05` | `2026-01-09` |

Select **Download Bars**. Workbench includes both dates. An empty **End date** requests data through now, which can exceed the [Stocks Basic end-of-day limit](https://massive.com/knowledge-base/article/on-the-free-basic-plan-when-can-i-pull-the-previous-trading-days-data).

## 4. Check the saved bars

For this range, expect **Downloaded 5 bars.** Choose **Close**. Expand **Data Inventory → 1 day → NASDAQ** and select **AAPL.NASDAQ**. Under **Historical Bars**, enter the same two dates and choose **View Bars**.

Look for one row per trading day from 5 to 9 January in the Terminal. Compare the **Close** values using unadjusted prices. Workbench requests raw bars, so a split-adjusted chart may differ.

<details>
<summary>No bars downloaded?</summary>

Check **Logs** for the Data Manager message. If the supplier is unavailable, confirm that your build includes Massive before trying a different key.

- **401** · Paste the API key again in `datafeed.password`.
- **403** · Check your plan and use a completed date in its history window. Stocks Basic releases the day’s bars at 8:15 p.m. New York time.
- **429** · Wait before trying again. [Stocks Basic allows five requests per minute](https://massive.com/knowledge-base/article/what-is-the-request-limit-for-massives-restful-apis).

</details>

<sub>[Massive API guide](https://massive.com/docs/rest/quickstart) · [Alpaca setup](alpaca.md) · [Time zones and trading days](../technical_reference/time_zones_and_trading_days.md)</sub>
