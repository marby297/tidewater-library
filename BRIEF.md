# Brief: read this first

State of the library on 14 Dec 2026. About 1,600 words. Everything here is in the desk's own words and points to a file
for detail. Do not read the PDFs; read this, then `index_short.md`, then the thread or note you need.

Reviewed on 14 Dec 2026: the headline figures were checked against the note text, and the dates and levels marked
"official" against the site's published data (Treasury, the Fed and the New York Fed) as of that day.

## What is in the library

- 95 Barclays PDFs, from Oct 2020 to 10 Dec 2026: two from 2020, one from 2021, the 2024 short-rate primer, and the rest
  from Jan 2025 onwards (thickest from Sep 2025 to Dec 2026). The index also lists 27 public research items and the
  desk's own debt-limit note, with summaries and links only.
- Three working files: how they say it, how they show it, what they watch (a table of topics checked against what the
  site covers). `VOICE.md` is the one-page version of the first two. Longer threads are in `threads/`.

## The story in nine points (as the dealers tell it)

1. **Late 2025 was tight.** Year-end bank balance sheets, heavy bill supply after the 2025 debt limit and a Treasury
   cash balance near $1tn pushed repo to the top of the range and filled the standing repo facility ($75bn on
   31 Dec 2025, official). The Fed ended runoff on 1 Dec 2025 and started bill purchases on 12 Dec 2025 at $40bn a
   month, earlier than the dealers expected.
2. **The leverage ratio changed in 2026.** The final rule (25 Nov 2025; early adoption Jan 2026, effective April 2026)
   cut the large banks' buffer and kept Treasuries in the measure. Nearly $2tn of exposure was added by the end of
   September, with more than $4tn of room left. Dealers took the short side of Treasury futures from hedge funds, the
   basis trade shrank and hedge fund demand for repo fell. Thread: `threads/slr.md`. The owner called this very important.
3. **So funding was soft in the first half of 2026.** Reserves fell to about 11% of bank assets with SOFR near the rate
   paid on reserves. Purchases fell from $40bn to $25bn in mid-April, $10bn in mid-May and zero from mid-August. The
   Desk read it as a downward shift in the reserve demand curve, not a change in banks' underlying demand.
4. **Money fund inflows stalled in 2026** (about $200bn against $450bn a year earlier): the yield edge over bank deposits
   fell from about 250bp to about 130bp, bank lending created deposits not fund shares, and hedge fund leverage that used
   to recycle cash into funds faded. Bills cheapened against swaps from September on heavy supply (about $810bn net in
   the second half), while overnight rates stayed calm until late November.
5. **Late November brought month-end pressure.** Treasury's cash stood at $1.03tn on 30 Nov and standing repo use was
   $23bn, $42bn and $34bn on 27 Nov, 30 Nov and 1 Dec (official). The dealers treated that as the trigger for restarting
   purchases, and the Fed's calendar for 14 Dec 2026 to 14 Jan 2027 does restart them at $10bn (official).
6. **Policy:** the Fed raised its range to 3.75-4.00% from 17 Sep 2026 (the first rise since 2023), held in October with
   dissents for a rise, and raised again to 4.00-4.25% from 10 Dec 2026 (official). The 10 Dec note read the meeting
   as hawkish, with eight participants seeing 75bp more in 2027.
7. **2027 outlook (30 Nov note):** softer funding on balance. The debt limit is expected to bind in mid to late February,
   curbing bills from March, with an x-date in late August or early September; a late deal would bring a sharp bill
   and cash rebuild and a Q4 reversal. First-quarter net bill supply a little over $500bn is the headwind. Room under
   the limit was $502bn on 10 Dec 2026 (official). Clearing of repo starts 30 Jun 2027 (cash trades at end-2026). The
   Fed's framework review is expected to keep ample reserves and shorten the portfolio.
8. **Regulation:** the final GSIB score rule (10 Dec 2026 note) starts averaging only with the new reporting form in 2028.
   Year-end 2026 and 2027 snapshots still feed the surcharges for 2028 to 2030, so the year-end incentive stays (the
   Tidewater year-end note was approved for that). Liquidity-rule changes that cut banks' demand for reserves are the
   long-run route to a smaller balance sheet.
9. **Treasury cash into repo:** the advisory committee studied it in May 2026; the dealers think a programme could run by
   mid-2027, perhaps from the May refunding, and suggest a first cap of $25-50bn. Customs-duty refunds (May to July 2026) moved the Treasury's cash balance.

## Other files

- `QUESTIONS.md` short answers to likely questions; `GLOSSARY.md` terms in plain English; `DECISIONS.md` the owner's calls;
  `SITE_IDEAS.md` a ranked backlog for the site; `VOICE.md` the one-page writing and charts sheet;
  `tools/library.py` checks and on-demand search.
- Own skills: `.claude/skills/library-intake` and `library-lookup`.

## Threads and primers

Read a thread only when the question needs it. Each one lists the index tags it draws on and is dated.

| File | What it holds |
|---|---|
| `threads/reserves-and-fed-balance-sheet.md` | Fed purchases, reserve demand, the framework review and the standing repo facility |
| `threads/treasury-cash-and-bill-supply.md` | Cash balance, bill supply, the refunding, buybacks, tariff refunds, the repo facility idea |
| `threads/debt-limit-2027.md` | The dealers' and the desk's views, and 2021 and 2025 |
| `threads/money-funds-deposits-and-bill-demand.md` | The 2026 inflow stall, the deposit yield gap and bill cheapening |
| `threads/clearing-mandate-and-repo-structure.md` | The 30 Jun 2027 deadline, repo segments, sponsored repo, haircuts and the primary dealers |
| `threads/slr.md` | The leverage ratio from 2020 to the final rule, plus hedge fund leverage and the basis. The owner called this very important |
| `threads/year-end-and-gsib-score.md` | The GSIB score, the final rule and year-end |
| `threads/calls-and-outcomes.md` | The dealers' calls against what happened: right on the regime, soft on Fed timing |
| `threads/primers.md` | What the primers teach (2024 short-rate primer, 6 Oct 2026 clearing primer, public repo series). The owner said primers are important |

Notes tagged `offscope` (outside the repo core), `reprint` and `superseded` are marked in `INDEX.md`; the first two are left out of
`index_short.md`.

## What the site covers and does not (14 Dec 2026)

Checked by reading the site's pages and engine on the Tidewater branch `claude/zen-mccarthy-c18k8n`, not by keyword
search. An earlier keyword check understated the site; the list below replaces it. The page-by-page map is at the top of
`WHAT_THEY_WATCH.md`.

- **Covers:** repo rates and volumes by segment (tri-party, GCF, DVP); a funding gauge (SOFR against the Fed's range and
  the fed funds rate, the top-of-market repo rate, GCF less tri-party, standing repo use, reserves); the Fed's weekly
  balances (reserves, reverse repo with the foreign official part, Treasury's account) and its purchase plan;
  settlements, auctions and buybacks; Treasury's cash with its quarter-end assumption and tax dates; a year-end page
  with quarter-ends and term over the turn; the calendar of pressure dates including the Canadian banks' quarter-end;
  primary dealers' weekly positions; DTCC sponsored volumes; and the site's core, money fund holdings by fund, family,
  dealer and sponsor, including repo cleared at FICC and the monthly mix of Treasuries, repo and the Fed's facility.
  The branch adds the debt-limit monitor (not live).
- **Does not:** the leverage ratio and bank room; reserves as a share of bank assets and SOFR's gap to the rate paid on
  reserves; hedge fund leverage and futures positions; the cleared share of the whole repo market (uncleared bilateral
  is missing); the spread between DVP and tri-party as a line; GSIB scores; haircuts; money fund yields against deposit
  rates; primary dealers' bill and coupon split; the Treasury repo programme; the Fed portfolio's maturity.

## Open decisions for the owner

- Whether to build anything in `SITE_IDEAS.md`. Nothing is built from it. The top rows are the debt-limit monitor's
  go-live, reserves against bank assets, and the leverage table.
- The Weekly compass series is missing for mid-July to October 2026 and for 16 Nov; nothing is filed between Nov 2020
  and Jan 2025 except one 2021 note and the 2024 primer. Earlier leverage-ratio notes and other primers would be wanted.
- The Tidewater environment still allows three extra hosts (two New York Fed blogs and the San Francisco Fed).
- Whether to add a guardrail hook in this repo (see `DECISIONS.md`).

## Habits worth keeping

`VOICE.md` holds them on one page, with what not to borrow. The short form: conclusion in the headline; what happened and
the one consequence in two sentences; offsets and the trigger named beside a reading; one comparison for each figure;
own a miss with its figures.
