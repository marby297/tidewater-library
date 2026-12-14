# Site ideas: a ranked backlog

Ideas for the Tidewater site that come from the library, in one place so a Tidewater session can pick from them. Nothing here
has been built or approved. Every number must be rebuilt from the official source named, in the desk's own words, never copied
from a note.

Reviewed and re-ranked on 14 Dec 2026 after reading the site's pages and engine on the Tidewater branch
`claude/zen-mccarthy-c18k8n`. The first version of this list was built on keyword searches and included things the site
already shows; those are listed at the bottom so they are not proposed again.

Ranking rule: how much of the 2026 story the idea explains, whether the owner has flagged the theme, and how little new data
it needs.

| # | Idea | What the site has today | What is missing | Official source | Effort | Priority | Thread |
|---|---|---|---|---|---|---|---|
| 1 | Go-live of the debt-limit monitor | Built on the branch: room under the limit, a Liquidity line, a sparing sentence in the Weekly | The owner's word to publish | Treasury's daily statement, Debt to the Penny | S (built) | High | `threads/debt-limit-2027.md` |
| 2 | Reserves as a share of bank assets, with SOFR's gap to the rate paid on reserves | Reserves weekly and in the funding gauge; SOFR against the range and fed funds | Bank assets (the ratio) and the rate paid on reserves (the gap). The pair is the dealers' test of ample all year | Fed H.4.1 and H.8; Fed rate announcements; New York Fed SOFR | S-M | High | `threads/reserves-and-fed-balance-sheet.md` |
| 3 | Leverage ratio table: each large bank's exposure and room by quarter | Nothing | The whole table. The owner called the leverage ratio very important and it explains the soft first half of 2026 | The banks' public regulatory filings; the agencies' final rule | M | High | `threads/slr.md` |
| 4 | GSIB scores by bank for the year-end note | A Year-end page (year-ends, quarter-ends, dealers, term over the turn) | Scores and the rule's timetable | The banks' public filings; the Fed's final rule | M | In progress (note approved by the owner) | `threads/year-end-and-gsib-score.md` |
| 5 | Cleared share of the whole repo market towards 30 Jun 2027 | DTCC sponsored volumes; money funds' repo cleared at FICC; OFR segments | Uncleared bilateral, so the share of the whole market; the deadline as a dated line | OFR repo data (public access to the uncleared series to confirm); the SEC's rule | M | Medium-high | `threads/clearing-mandate-and-repo-structure.md` |
| 6 | DVP less tri-party as one line: what dealers earn between lenders and borrowers | Both rates daily; GCF less tri-party in the gauge | The DVP less tri-party spread and a sentence on what it measures | OFR repo data the site already reads; the New York Fed's article of 1 Sep 2026 for the method | S | Medium | `threads/clearing-mandate-and-repo-structure.md` |
| 7 | Hedge fund leverage: leveraged funds' and dealers' Treasury futures positions | Nothing | A weekly line showing the short side moving from funds to dealers, the other half of the leverage-ratio story | CFTC weekly positions report | M | Medium | `threads/slr.md` |
| 8 | Money fund yield against bank deposit rates | Fund holdings and the monthly asset mix | The yield gap that explains the 2026 inflow stall | SEC money fund filings for yields; Fed H.8 and bank filings for deposit costs | M | Medium | `threads/money-funds-deposits-and-bill-demand.md` |
| 9 | Primary dealers' bill and coupon positions beside the existing card | Repo, reverse repo, net position, fails | The split by bills and coupons | New York Fed primary dealer statistics (already read) | S | Medium | `threads/clearing-mandate-and-repo-structure.md` |
| 10 | A Reading-row watch for the framework review and any move to clear the standing repo facility | The Fed page and its watch list | Confirm these two items are on the watch list; add if not | Fed statements and speeches | S | Medium | `threads/reserves-and-fed-balance-sheet.md` |
| 11 | Repo haircuts, share with none | Nothing | A quarterly line | OFR repo data | M | Low | `threads/clearing-mandate-and-repo-structure.md` |
| 12 | The Fed portfolio's maturity and bill share | Fed holdings read for settlements; the purchase plan | The portfolio's structure over time | New York Fed holdings data (already read) | S-M | Low until the framework review reports | `threads/reserves-and-fed-balance-sheet.md` |
| 13 | Customs refunds line on Treasury's cash | Treasury's cash daily | A one-off flow line | Treasury's daily statement | S | Low: may not recur | `threads/treasury-cash-and-bill-supply.md` |

Effort: S = a few hours on data the site already reads; M = a new source and a table; L = a new data access or method.

## Already on the site: do not propose again

- **Dealers' share of money fund repo.** It is the site's core: dealer, family, fund and sponsor pages.
- **Treasury's quarter-end cash assumption and tax dates.** On the Treasury's cash card, from the borrowing estimates.
- **Repo segments.** Tri-party, GCF and DVP rates and volumes are on the Repo market page. Only the spread in row 6 is missing.
- **Money funds' swap between repo and bills.** The Asset mix page shows Treasuries, repo and the Fed's facility by month.
- **Foreign official reverse repo balance.** On Fed balances each week.
- **Canadian banks' quarter-end.** In the funding gauge's calendar.
- **Sponsored volumes and SOFR volume.** Both are on the Repo market page.

## How a Tidewater session should use this

A library session builds none of this: it sends the idea to the Tidewater session. There: pick one row, read its thread, read the page it would sit on to confirm the gap, rebuild the numbers from the source, write in
the site's voice (`VOICE.md` and the site's own guide) and publish only with the owner's explicit word.
