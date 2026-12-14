# Brief: read this first

State of the library on 14 Dec 2026. About 1,500 words. Everything here is in the desk's own words and points to a file
for detail. Do not read the PDFs; read this, then `index_short.md`, then the thread or note you need.

## What is in the library

- 95 Barclays PDFs, from Oct 2020 to 7 Dec 2026: two from 2020, one from 2021, the 2024 short-rate primer, and the rest
  from Nov 2025 onwards (thickest from Sep 2025 to Dec 2026). The index also lists 27 public research items and the
  desk's own debt-limit note, with summaries and links only.
- Three working files: how they say it, how they show it, what they watch (a table of topics checked against what the
  site covers). Longer threads are in `threads/`.
- The site's own coverage is checked against its code on the Tidewater branch `claude/zen-mccarthy-c18k8n` as of
  14 Dec 2026. Re-check before saying a topic is not covered.

## The story in nine points (as the dealers tell it)

1. **Late 2025 was tight.** Year-end bank balance sheets, heavy bill supply after the 2025 debt limit and a Treasury
   cash balance near $1tn pushed repo to the top of the range and filled the standing repo facility. The Fed ended
   runoff on 1 Dec 2025 and started bill purchases on 12 Dec 2025 at $40bn a month, earlier than the dealers expected.
2. **The leverage ratio changed in 2026.** The final rule (25 Nov 2025; early adoption Jan 2026, effective April 2026)
   cut the large banks' buffer and kept Treasuries in the measure. About $2tn of exposure was added by September with about
   $4tn unused. Dealers took the short side of Treasury futures from hedge funds, the basis trade shrank and hedge fund
   demand for repo fell. Thread: `threads/slr.md`. The owner called this very important.
3. **So funding was soft in the first half of 2026.** Reserves fell to about 11% of bank assets with SOFR near the rate
   paid on reserves. Purchases fell from $40bn to $25bn, $10bn in May and zero from mid-August. The Desk read it as a
   downward shift in the reserve demand curve, not a change in banks' underlying demand.
4. **Money fund inflows stalled in 2026** (about $200bn against $450bn a year earlier): the yield edge over bank deposits
   fell from about 250bp to 130bp, bank lending created deposits not fund shares, and hedge fund leverage that used to
   recycle cash into funds faded. Bills cheapened against swaps from September on heavy supply (about $810bn net in the
   second half), while overnight rates stayed calm until late November.
5. **Late November brought month-end pressure** and standing repo use of $23-42bn a day, which the dealers treated as
   the trigger for restarting purchases at $10bn a month in mid-December.
6. **Policy:** the Fed raised rates in September 2026 (first since 2023, to 3.75-4.00%), held in October with dissents
   for a rise and was expected to move again in December; the 10 Dec note read the FOMC as hawkish.
7. **2027 outlook (30 Nov note):** softer funding on balance. The debt limit is expected to bind in mid to late February,
   curbing bills from March, with an x-date in late August or early September; a late deal would bring a sharp bill
   and cash rebuild and a Q4 reversal. First-quarter net bill supply near $500bn is the headwind. Clearing of repo starts
   30 Jun 2027 (cash end-2026). The Fed's framework review is expected to keep ample reserves and shorten the portfolio.
8. **Regulation:** the final GSIB score rule (10 Dec 2026) keeps the year-end incentive for 2026 and 2027 because averaging
   starts only with the new reporting form in 2028 (the Tidewater year-end note was approved for that). Liquidity-rule
   changes that cut banks' demand for reserves are the long-run route to a smaller balance sheet.
9. **Treasury cash into repo:** the advisory committee studied it in May 2026; the dealers expect a facility by the May 2027
   refunding with small caps ($25-50bn). Customs-duty refunds (May to July 2026) moved the Treasury's cash balance.

## Other files

- `QUESTIONS.md` short answers to likely questions; `GLOSSARY.md` terms in plain English; `DECISIONS.md` the owner's calls;
  `SITE_IDEAS.md` a ranked backlog for the site (13 ideas, provisional ranking); `tools/library.py` checks and on-demand search.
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
| `threads/year-end-and-gsib-score.md` | The GSIB score, the final rule of 10 Dec 2026 and year-end |
| `threads/calls-and-outcomes.md` | The dealers' calls against what happened: right on the regime, soft on Fed timing |
| `threads/primers.md` | What the primers teach (2024 short-rate primer, 6 Oct 2026 clearing primer, public repo series). The owner said primers are important |

Notes tagged `offscope` (outside the repo core), `reprint` and `superseded` are marked in `INDEX.md`; the first two are left out of
`index_short.md`.

## What the site covers and does not (14 Dec 2026)

- Covers: SOFR and the tri-party rate, standing repo use, reverse repo, reserves, the Fed purchase plan, settlements,
  Treasury cash, bills against repo, sponsored repo by fund and dealer, the primary dealers' weekly positions, money fund
  holdings from the filings. The Tidewater branch adds the debt-limit monitor (not live).
- Does not: the leverage ratio and bank leverage room, hedge fund leverage and the basis, the repo segments and spread
  (the Desk's three-segment view), the cleared share of repo and the clearing deadline, haircuts, reserves as a share of bank
  assets, the Treasury repo facility, tariff refunds, the Fed's framework review, bank deposit and money fund yield gap.
  Full list with priorities: the table in `WHAT_THEY_WATCH.md`.

## Open decisions for the owner

- Whether to build anything in `SITE_IDEAS.md` (the leverage table, reserves-to-assets and the cleared share rank highest). Nothing is built.
- A stronger-model pass is recommended for the voice cheat sheet and a review of this brief, `QUESTIONS.md` and `SITE_IDEAS.md`.
- The Weekly compass series is missing for mid-July to October 2026 and for 16 Nov; nothing is filed before Oct 2020 except
  one 2021 note and the 2024 primer. Earlier SLR notes ("Why we think it helps") and other primers would be wanted.
- The Tidewater environment now allows three extra hosts (two New York Fed blogs and the San Francisco Fed).

## Habits worth keeping (how they write and show it)

Lead with the conclusion in the title; two-sentence standfirst; name the offsets beside the call; give the trigger for a
view; own a missed forecast; give figures as comparisons (a percentile or a prior level), not stacks of numbers. See
`HOW_THEY_SAY_IT.md` and `HOW_THEY_SHOW_IT.md` for the full lists.
