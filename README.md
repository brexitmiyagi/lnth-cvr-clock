# lnth-cvr-clock

Data and code behind my Seeking Alpha piece on Lantheus (LNTH), December 2026. At $102.10 the stock prices the CVR at about $3.15 (95% closing odds, a broken deal around $86). My model puts it at about $1.77, mostly because neurology is well behind the plan the CVR was priced on and the prostate tier gets tested in 2030, the first full year after TruVu's pass-through runs out. That's a SELL, a modest one, about $1.39 a share or 1.4% of the price.
## How to run

Python 3, standard library only. From anywhere:

python scripts/cvr_under_plan.py
python scripts/spread_math.py
python scripts/tpt_clock.py
python scripts/psma_share.py
python scripts/financing_and_holders.py
python scripts/protection_clocks.py
python scripts/price_per_dose.py
python scripts/cvr_notch.py
python scripts/plan_vs_actual.py
python scripts/annualized_and_scenarios.py
python scripts/cms_office_claims.py
python scripts/arb_holders.py
python scripts/cvr_model.py
python scripts/opps_payment_gap.py
python scripts/tieout.py

## What each script does

cvr_under_plan.py lines management's forecast from the merger proxy up against every CVR hurdle, shows the headroom, and rebuilds Morgan Stanley's $3.51 CVR value ($3.50 here, rounding). It also prints my rougher coin-flip case.

spread_math.py works out the cash spread, the T-bill hurdle for different closing dates, the CVR value you need just to match bills, and the completion odds the price implies for a few CVR values and break prices.

tpt_clock.py prints Pylarify's revenue change after its pass-through status ended, how big a 2030 drop the first prostate hurdle can take, and every PSMA pass-through window I could date with its length. Four of them are actual and all four are exactly three years.

price_per_dose.py takes Q4 2025 Pylarify revenue and the roughly 4% volume growth management gave on the call and works out the change in net revenue per dose.

plan_vs_actual.py compares the first nine months of 2026 with management's 2026 plan for each CVR franchise and shows what neurology looks like if its shortfall persists. cvr_under_plan.py prints the CVR value under that neurology case too.

annualized_and_scenarios.py turns the spread into an annualized return against bills and builds the three-way table (on time, late, break) on a common November 30, 2027 date for a few sets of odds. Change the odds and see.

cvr_model.py is the main valuation. It scales management's plan for all three franchises by how 2026 is tracking against it (three reported quarters plus a fourth extended on each line's own trend), then gives each CVR tier a probability (Pylarify's 2025 post-subsidy drop for the prostate cliff, a spread around the scaled path for neurology and Definity), discounts the result to closing, works out the CVR value the stock price implies for given closing odds and break prices, and prints the sensitivity table behind the dot-plot chart.

cms_office_claims.py uses CMS's public practitioner claims data to size Medicare's office and imaging-center channel for Pylarify, where pass-through doesn't apply.

arb_holders.py adds up the event-driven funds in the Q3 2026 13F holder list and compares them with the 35% of CVRs needed to sue. Which funds count as event-driven is my call.

opps_payment_gap.py prints Medicare's hospital payment per millicurie for each PSMA agent in the July 2026 and proposed 2027 OPPS Addendum B, and how much Posluma's rate falls when its pass-through ends.

cvr_notch.py sizes each $1.00 of CVR in dollars (65.3 million shares) and shows how little revenue has to move to drop the prostate and Definity tiers under their hurdles.

psma_share.py compares Pylarify with Telix's Precision Medicine line in Q3 2025 and Q3 2026 (share of the pair and growth).

financing_and_holders.py prints Farallon's Q3 selling from its 13G filings and the debt share of Curium's committed funding.

protection_clocks.py lists when each protection on Pylarify (pass-through, NCE exclusivity, a 30-month stay for a hypothetical filer) runs out relative to the 2030 test year.

tieout.py checks the rebuild against the filings and fails if something stops matching.

## Data

quarterly_2026.csv has Q1 to Q3 2026 revenue by franchise from the Q2 release and the Q3 10-Q.

actuals_9m_2026.csv has Q3 and nine-month 2026 revenue by franchise from the Q3 10-Q. office_setting_fees_noridian.csv has the Noridian Part B fee schedule rows for the PSMA codes, quoted as shown.

cvr_enforcement_terms.csv has the enforcement terms from the CVR agreement form (Annex B of the proxy), quoted.

deal_terms.csv, cvr_tiers.csv, management_projections.csv and pylarify_history.csv, each row with its source.

## Sources

Merger 8-K, Aug 3 2026: https://www.sec.gov/Archives/edgar/data/1521036/000119312526331138/d167446d8k.htm
Definitive merger proxy, Sep 8 2026: https://www.sec.gov/Archives/edgar/data/1521036/000119312526384284/d180727ddefm14a.htm
Second Request 8-K, Oct 22 2026: https://www.sec.gov/Archives/edgar/data/1521036/000119312526428324/d19181d8k.htm
HSR refiling 8-K, Sep 21 2026: https://www.sec.gov/Archives/edgar/data/1521036/000119312526396654/d148743d8k.htm
Vote results 8-K, Oct 14 2026: https://www.sec.gov/Archives/edgar/data/1521036/000119312526421732/d183496d8k.htm
Q3 2026 10-Q: https://www.sec.gov/Archives/edgar/data/1521036/000119312526448622/lnth-20260930.htm
FY2025 10-K: https://www.sec.gov/Archives/edgar/data/1521036/000119312526073498/lnth-20251231.htm
CY2027 OPPS final rule (pass-through duration): https://public-inspection.federalregister.gov/2026-22739.pdf
Treasury daily par yield curve (CSV, 2026): https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv
Nasdaq LNTH price history (API): https://api.nasdaq.com/api/quote/LNTH/historical?assetclass=stocks&fromdate=2026-07-20&limit=120&todate=2026-12-12

Other sources: HFMA comparison of proposed CY2027 OPPS Addendum B with July 2026 Addendum B https://www.hfma.org/payment-reimbursement-and-managed-care/comparison-of-proposed-2027-opps-addendum-b-with-july-2026-addendum-b/ (spreadsheet https://www.hfma.org/wp-content/uploads/2026/07/510142_Comparison_of_Proposed_2027_OPPS_Addendum_B_with_July_2026_Addendum_.xlsx) ; Lantheus Tauklarify approval release (Aug 14 2026) https://investor.lantheus.com/node/17161 ; Curium fast track release (Nov 23 2026) https://www.curiumpharma.com/curium-receives-fda-fast-track-designation-for-investigational-copper-cu-64-psma-it-in-prostate-cancer ; CMS Medicare Physician & Other Practitioners by Geography and Service API, 2024 https://data.cms.gov/data-api/v1/dataset/6fea9d79-0129-4e4c-b1b8-23cd86a4f435/data?filter[HCPCS_Cd]=A9595&filter[Rndrng_Prvdr_Geo_Lvl]=National and 2023 https://data.cms.gov/data-api/v1/dataset/ddee9e22-7889-4bef-975a-7853e4cd0fbb/data ; Nasdaq institutional holdings (13F) https://api.nasdaq.com/api/company/LNTH/institutional-holdings ; Tauklarify approval release (Aug 14 2026) https://finviz.com/news/382326/lantheus-announces-fda-approval-of-tauklarify-florquinitau-f-18-injection-an-f18-labeled-tau-pet-imaging-agent-for-alzheimers-disease ; Noridian JF Part B radiopharmaceutical fee schedule https://med.noridianmedicare.com/en/web/jfb/fees-news/fee-schedules/radiopharmaceutical-fees and JE https://med.noridianmedicare.com/en/web/jeb/fees-news/fee-schedules/radiopharmaceutical-fees ; CMS CY2018 OPPS final rule, section V.A.2 on quarterly expiration and a pass-through period as close to a full 3 years as possible (adopted in the CY2017 rule) https://www.federalregister.gov/documents/full_text/xml/2017/12/14/R1-2017-23932.xml ; Delaware Supreme Court on Fortis Advisors v. Johnson & Johnson (Auris earnout), via Harvard Law School Forum https://corpgov.law.harvard.edu/2026/02/09/delaware-supreme-courts-earnout-decision-reinforces-primacy-of-contract-and-illustrates-the-limits-of-the-implied-covenant/ ; One Idea Per Day on the $5 of $12 point https://oneideaperday.substack.com/p/lnth-managements-own-forecast-earns ; CMS Transmittal 13425 (October 2025 OPPS update, Locametz pass-through end and Gozellix A9616 start) https://www.cms.gov/files/document/r13425cp.pdf ; CMS Transmittal 13258 (July 2025 OPPS update) https://www.cms.gov/files/document/r13258cp.pdf and July 2025 I/OCE https://www.cms.gov/files/document/r13256cp.pdf (Illuccix A9596 off pass-through from July 1, 2025) ; Illuccix pass-through start https://www.auntminnie.com/clinical-news/molecular-imaging/article/15631103/telix-gets-pass-through-status-for-illuccix ; Locametz pass-through start (Novartis reimbursement guide) https://www.cdn.fuse.novartis.com/FA-11400799%20LOCAMETZ%20Reimbursement%20Guide%20-%20Digital%20-%205.25/FA-11400799.PDF ; CMS Transmittal 13032 (Pylarify pass-through ending Dec 31, 2024) https://www.cms.gov/files/document/r13032cp.pdf ; Lantheus Q4 2025 release https://lantheusholdings.gcs-web.com/news-releases/news-release-details/lantheus-reports-fourth-quarter-and-full-year-2025-financial and call transcript https://news.alphastreet.com/lantheus-holdings-inc-lnth-q4-2025-earnings-call-transcript/amp/ ; Diagnostic Imaging on the Cu-64 trials https://www.diagnosticimaging.com/view/fda-fast-track-designation-emerging-pet-ct-i-t-agent-prostate-cancer ; CMS Transmittal 13978 (October 2026 OPPS update) https://www.cms.gov/files/document/r13978cp.pdf ; Posluma pass-through release https://www.biospace.com/blue-earth-diagnostics-announces-cms-transitional-pass-through-payment-reimbursement-code-for-posluma-flotufolastat-f-18-injection-effective-october-1-2023 ; CY2027 OPPS final rule (Federal Register) https://www.federalregister.gov/documents/2026/11/06/2026-22739/medicare-program-hospital-outpatient-prospective-payment-and-ambulatory-surgical-center-payment ; FDA Paragraph IV list (23 Nov 2026) https://www.fda.gov/media/166048/download ; Telix Q3 2026 release https://www.nasdaq.com/press-release/telix-reports-third-quarter-2026-financial-performance-2026-10-20 ; Gozellix pass-through release https://markets.financialcontent.com/concordmonitor/article/gnwcq-2025-9-23-cms-grants-transitional-pass-through-status-for-gozellix ; Cleary Gottlieb CVR study https://www.clearygottlieb.com/-/media/files/clearys-pharma-bites/clearys-pharma-bites-contingent-value-rights-in-pharma-deals.pdf ; Farallon 13G/A https://www.sec.gov/Archives/edgar/data/1521036/000090883426000534/primary_doc.xml ; Pentwater 13G https://www.sec.gov/Archives/edgar/data/1521036/000091957426008136/primary_doc.xml ; FDA approval letter for Curium's Bexlutry (NDA 218525) https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/218525Orig1s000ltr.pdf and Targeted Oncology on the Cu-64 PSMA I&T fast track https://www.targetedonc.com/view/copper-cu-64-psma-it-fast-track-prostate-cancer-pet

## Things to be careful with

The Addendum B rates come from HFMA's compilation of CMS's files. The 2027 numbers are from the proposed rule, not the final one.

The fourth quarter is extended on each line's Q1 to Q3 trend. If you annualize the neurology exit rate against the 2027 plan instead, the CVR is worth more and the gap shrinks to about $1.02. Applying that method to all three lines gives a smaller CVR, because prostate and Definity exit rates sit below their 2027 plan.

The spreads in cvr_model.py (3 points on the prostate drop, 15% on neurology, 4% on Definity) are my choices. The sensitivity table shows what happens when you change them.

The office-channel share is an upper bound. It assumes imaging centers pay Lantheus no more than Medicare allows them for the drug. It covers traditional Medicare only.
The 13F list is a quarter old and the event-driven labels are mine.

The scenario odds are illustrative. The break date (March 1 2027) and break prices are my assumptions.
The Noridian fees cover one contractor's states and don't state units for most codes. I only use them to compare Pylarify with TruVu.

The TruVu and Gozellix pass-through end dates are my assumption. The rule says at least two and not more than three years, and the four PSMA scans with actual dates all got exactly three.
The Q4 2025 volume figure is management's "approximately 4%". An analyst on the call recalled 3%, which gives about -12% per dose instead of -13%.
The share count is the record-date figure from the vote 8-K. The CVR count at closing may differ slightly with equity awards.
Management's forecast was made before the deal and hasn't been updated.
The 15% discount rate for the CVR and the break price (top of Morgan Stanley's comps range plus the $1.53 fee) are my judgment calls. Change them in the scripts and see what happens.
The CVR is paid by Curium's US parent. I haven't modeled its credit.
Telix's Precision Medicine line includes small non-PSMA and ex-US revenue, so the share numbers are approximate.
The exhibits in the article map to scripts like this: Exhibit 1 and 6 cvr_model.py, Exhibit 2 cvr_model.py and cvr_under_plan.py, Exhibit 3 cvr_model.py and plan_vs_actual.py, Exhibit 4 tpt_clock.py, Exhibit 5 opps_payment_gap.py.
The FTC numbers in the article (20 Second Requests, 8 merger enforcement actions in fiscal 2025) come from the FTC and DOJ HSR annual report: https://www.ftc.gov/system/files/ftc_gov/pdf/fy_2025_hsr_annual_report_for_transmittal_to_congress.pdf

## Corrections

None so far.

