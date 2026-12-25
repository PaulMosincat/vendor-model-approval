# Merrowgate Desk · Vendor model approval

[Desktop preview](dashboard.png) · [Mobile preview](mobile.png) · [Download the HTML](index.html) · [Shared review](../README.md)

A bank reviewer needs to know whether a vendor returned the requested fraud model version and whether the update performs well enough to release. A matching version alone cannot answer the second question.

![Card payments review showing a matching version and four missed cases against a limit of two](dashboard.png)

## Try the review

Open the local `index.html` in a browser. On GitHub, download the raw HTML first. No server, account or network access is needed.

Start with **Card payments**. Both versions in the verification check say fraud-v2. The current model missed one case and the update missed four. The bank allows two. The reviewer should return the update to the vendor.

Select another review from **Review queue** or the dashboard, then choose **Run comparison**. Use **Reports** to preview or download the current decision before switching. **Bank policy** explains the order of checks.

| Review | Expected recommendation | Why |
| --- | --- | --- |
| Debit card purchases | Approve | Misses fall from one to zero and false alarms stay level. |
| Online bank transfers | Block | The vendor reports the old version. Skip evaluation. |
| Wire transfers | Review | The baseline is missing. Request comparable evidence. |
| Contactless payments | Review | Misses rise but stay within the limit. |
| Merchant payouts | Review | Fewer misses come with more false alarms. |

**Scope.** The payment names describe fictional examples. The page uses synthetic aggregate results and predefined evidence conditions. Simulated verification compares version text only. It cannot prove which model ran. Nothing deploys, and reloading resets the session.

## Keyboard and review checks

Tab through Dashboard, Review queue, Reports and Bank policy. Enter opens a view and moves focus to its heading. On Dashboard, tab to Review, use arrow keys to select, then tab to Run comparison and press Enter. The live status announces the decision. Tab again to download the report. Switching reviews clears the result and disables download.

Browser checks covered all 13 decisions, export contents, clearing old results and withholding counts when evaluation stops. Checked dashboard width at 320, 390, 768 and 1400 pixels. Screen-reader testing and joint review remain open.

**Mustafa’s review** · Can you find the baseline, bank limit and decision reason without guidance? Check that Wire transfers shows Review and no counts. Record feedback in the [Week 3 summary](../README.md).
