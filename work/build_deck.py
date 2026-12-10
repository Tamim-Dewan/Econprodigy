import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deckkit import *

TEAM = "Team_TTA"
LEADER = "Tamim Dewan Zihad"
CH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "charts")
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = Deck()
page = [0]


# ------------------------------------------------------------------ helpers
def header(kicker, title, sub=None):
    d.new_slide()
    page[0] += 1
    kw = 0.22 + 0.085 * len(kicker)
    d.rect(0.6, 0.42, kw, 0.34, fill=NAVY, radius=0.07)
    d.text(0.6, 0.42, kw, 0.34, kicker, size=10.5, color=WHITE, font="bold", align="c", valign="m")
    d.text(0.6, 0.86, 12.1, 0.62, title, size=25, font="display", ls=1.1)
    if sub:
        d.text(0.6, 1.47, 12.1, 0.36, sub, size=12.5, color=MUTED, ls=1.2)
    d.text(0.6, 7.13, 8, 0.22, f"EconProdigy 8.0  |  Round 1: The First Brief  |  {TEAM}", size=8, color=MUTED)
    d.text(12.0, 7.13, 0.73, 0.22, f"{page[0]:02d}", size=8.5, color=MUTED, font="bold", align="r")


def source(t):
    d.text(0.6, 6.86, 12.1, 0.25, "Source: " + t, size=7.5, color=MUTED, ls=1.15)


def card(x, y, w, h, title=None, body=None, fill=WHITE, line=PANEL_LINE, tsize=12, bsize=10, tcol=INK, bcol=INK, pad=0.16, bullet=False, space=3, radius=0.12, ls=1.25):
    d.rect(x, y, w, h, fill=fill, line=line, radius=radius)
    yy = y + pad
    if title:
        th = 0.3 if tsize <= 12.5 else 0.42
        d.text(x + pad, yy, w - 2 * pad, th, title, size=tsize, font="bold", color=tcol, ls=1.15)
        yy += th + 0.04
    if body:
        d.text(x + pad, yy, w - 2 * pad, y + h - yy - pad * 0.6, body, size=bsize, color=bcol, bullet=bullet, space=space, ls=ls)


def pill(x, y, t, fill=NAVY, col=WHITE, size=9, w=None):
    w = w or (0.2 + 0.072 * len(t))
    d.rect(x, y, w, 0.27, fill=fill, radius=0.06)
    d.text(x, y, w, 0.27, t, size=size, color=col, font="bold", align="c", valign="m")
    return w


def band(x, y, w, h, t, size=13):
    d.rect(x, y, w, h, grad=(NAVY_DEEP, NAVY_2), grad_angle=0, radius=0.12)
    d.text(x + 0.25, y, w - 0.5, h, t, size=size, color=WHITE, font="semi", valign="m", ls=1.25, accent="#A9BBFD")


def table(x, y, colw, rows, rowh, head_fill=NAVY, size=9, head_size=9.5, zebra=True, first_bold=True, valign="m", line=PANEL_LINE, hl_rows=()):
    """rows[0] is the header. rowh: float or list."""
    W_ = sum(colw)
    yy = y
    for ri, r in enumerate(rows):
        h = rowh[ri] if isinstance(rowh, list) else rowh
        if ri == 0:
            d.rect(x, yy, W_, h, fill=head_fill, radius=0.0)
        else:
            fill = "#FFF6E5" if ri in hl_rows else (WHITE if (ri % 2 or not zebra) else "#F3F5FE")
            d.rect(x, yy, W_, h, fill=fill, line=None)
            d.line(x, yy + h, x + W_, yy + h, color=line, lw=0.6)
        xx = x
        for ci, cell in enumerate(r):
            if ri == 0:
                d.text(xx + 0.08, yy, colw[ci] - 0.14, h, cell, size=head_size, color=WHITE, font="bold", valign="m", ls=1.15)
            else:
                f = "bold" if (ci == 0 and first_bold) else "body"
                d.text(xx + 0.08, yy + 0.04, colw[ci] - 0.14, h - 0.08, cell, size=size, font=f, valign=valign, ls=1.2)
            xx += colw[ci]
        yy += h
    return yy


# ================================================================== 0 TITLE
d.new_slide(NAVY_DEEP)
d.rect(0, 0, W, H, grad=(NAVY_DEEP, NAVY_2), grad_angle=35)
d.rect(8.9, -1.2, 6.5, 6.5, fill="#1A2CB0", radius=3.2)
d.rect(10.2, 3.6, 5, 5, fill="#2742A5", radius=2.5)
d.rect(0.8, 0.75, 4.35, 0.36, fill=WHITE, radius=0.08)
d.text(0.8, 0.75, 4.35, 0.36, "EconProdigy 8.0  |  Round 1: The First Brief", size=11, font="bold", color=NAVY_DEEP, align="c", valign="m")
d.text(0.8, 1.75, 9, 0.5, "Bangladesh and the cost of recovery", size=20, color="#C9D3FB", font="semi")
d.text(0.8, 2.3, 10, 1.3, "Every Sale Counts", size=66, color=WHITE, font="display", ls=1.0)
d.text(0.8, 3.55, 8.6, 1.0, "One plan to widen the tax net, spend the gains with care, and move shop payments from cash to Bangla QR", size=19, color=WHITE, ls=1.3)
d.text(0.8, 4.85, 9, 0.4, "Credit  –  Currency  –  Capitalization", size=17, color="#A9BBFD")
d.line(0.8, 5.6, 6.5, 5.6, color="#4E5FC9", lw=1)
d.text(0.8, 5.75, 9, 0.35, "Prepared for the Ministry of Finance and Bangladesh Bank by the CAL Research team", size=12, color="#C9D3FB")
d.text(0.8, 6.15, 9, 0.35, f"{TEAM}  ·  Team lead: {LEADER}  ·  December 2026", size=12, color=WHITE, font="bold")

# ================================================================== 1 EXEC SUMMARY
header("Executive summary", "Make sales visible, then make visibility worth it",
       "Bangladesh does not need higher tax rates. It needs fewer tax breaks, more recorded sales, and a reason for shops to stay digital.")
cols = [
    ("1", "Widen the base, not the rates",
     ["Tax revenue rises from **7.0% to 8.6% of GDP by FY29**, about **Tk 1.3 trillion** a year.",
      "Five measures: an exemption sunset law, data-led VAT compliance, a tobacco excise act, a wider income-tax base and a simple tax for shops that go digital.",
      "The rate-led alternative is faster but hits the poor and pushes shops back to cash."]),
    ("2", "Spend the space with discipline",
     ["**Protect** interest and social spending; **change** energy subsidies and bank rescues; **defer** new projects.",
      "Households keep lifeline tariffs; industry and the richest users move to cost recovery over three years.",
      "Deficit **0.9% of GDP lower** by FY29: about **Tk 740 bn** less government borrowing, which frees bank lending for firms."]),
    ("3", "Fix Bangla QR's exit, not its entry",
     ["Shops avoid QR because **getting money back out costs 1.3–1.85%**, and they fear the tax office.",
      "Free QR payments to suppliers, zero fees on small tickets funded openly, and paid interchange on larger ones.",
      "A legal safe harbour and a **3% turnover tax on QR sales vs 4% on cash** make going digital pay."]),
]
for i, (n, t, body) in enumerate(cols):
    x = 0.6 + i * 4.1
    d.rect(x, 2.05, 3.9, 3.85, fill=WHITE, line=PANEL_LINE, radius=0.14)
    d.oval(x + 0.2, 2.25, 0.46, NAVY)
    d.text(x + 0.2, 2.25, 0.46, 0.46, n, size=15, color=WHITE, font="bold", align="c", valign="m")
    d.text(x + 0.8, 2.25, 2.95, 0.5, t, size=14, font="bold", valign="m", ls=1.1)
    d.text(x + 0.22, 2.95, 3.5, 2.9, body, size=12, bullet=True, space=8, ls=1.3)
band(0.6, 6.08, 12.1, 0.68, "The link: every QR sale is a record. A fair, simple tax on that record funds the incentives that create more records, and the extra revenue eases the pressure on banks, the taka and the energy bill.", size=12)

# ================================================================== 2 SCENARIO
header("Scenario analysis", "The external squeeze has eased. The fiscal squeeze has not.")
tiles = [
    ("Currency", "Tk 124.22", "per US$ (Oct 2026), from Tk 86 in Feb 2022. Reserves recovered to US$33.9 bn gross (3 Dec), but the IMF programme was exited in May 2026."),
    ("Public finance", "6.8%", "tax/GDP in FY25. Interest takes 31% of revenue. FY26 NBR collection fell Tk 87,500 cr short; FY27 is already Tk 50,000 cr behind."),
    ("Energy", "~1.5%", "of GDP on power and gas subsidies (FY25). Capacity payments Tk 420 bn; 45% of FY27's subsidy was spent in three months."),
    ("Banks", "33.8%", "of loans non-performing (Sep 2026). Capital shortfall Tk 3.09 lakh cr, about 5% of GDP. Private credit growth: 4.2%, a record low."),
    ("Payments", "2.4%", "of adults paid in a shop by phone or card (2024). Merchant payments are just 4.2% of mobile-money value."),
]
for i, (k, big, txt) in enumerate(tiles):
    x = 0.6 + i * 2.44
    d.rect(x, 1.6, 2.32, 2.3, fill=WHITE, line=PANEL_LINE, radius=0.12)
    d.text(x + 0.16, 1.72, 2.0, 0.28, k, size=11, font="bold")
    d.text(x + 0.16, 2.0, 2.0, 0.5, big, size=24, font="display", color=NAVY)
    d.text(x + 0.16, 2.55, 2.04, 1.32, txt, size=9.6, color=INK, ls=1.22)
d.rect(0.6, 4.05, 5.95, 2.75, fill=PANEL, line=PANEL_LINE, radius=0.14)
d.text(0.8, 4.13, 5.6, 0.3, "Interest now costs almost as much as the development budget", size=11, font="bold")
d.image(os.path.join(CH, "interest_vs_adp.png"), 0.8, 4.5, 5.55)
d.rect(6.75, 4.05, 5.95, 2.75, fill=PANEL, line=PANEL_LINE, radius=0.14)
d.text(6.95, 4.13, 5.6, 0.3, "Banks now fund most of the deficit (81.5% in FY26 so far)", size=11, font="bold")
d.image(os.path.join(CH, "financing_mix.png"), 6.95, 4.5, 5.55)
source("Case Exhibits 1–3 (Ministry of Finance, Bangladesh Bank); World Bank (2026); IMF (2026a); Bangladesh Post (2026); The Daily Star (2026, Nov 23); TBS (2026, Nov 20); BB (2026a); World Bank (2025a).")

# ================================================================== 3 PEERS
header("Benchmarking", "Against its peers, Bangladesh taxes least and pays digitally least")
d.rect(0.6, 1.5, 12.1, 2.85, fill=WHITE, line=PANEL_LINE, radius=0.14)
d.image(os.path.join(CH, "peers.png"), 0.8, 1.64, 11.7)
lessons = [
    ("Sri Lanka", "Revenue rose from 8.2% to 13.5% of GDP in 2022–24, mostly by raising VAT to 18% in a crisis. Fast, but painful for households."),
    ("Vietnam", "51% of adults pay merchants digitally. From 2026, 5 million household businesses drop lump-sum tax and issue e-invoices from cash registers."),
    ("India", "UPI is free for merchants; the budget funds the gap (₹1,500–3,600 cr a year). Presumed profit is 6% on digital receipts vs 8% on cash."),
    ("Pakistan", "The 2024 Tajir Dost scheme signed up ~70,000 shops but collected almost nothing. Registration without a reward does not work."),
]
for i, (c, t) in enumerate(lessons):
    x = 0.6 + i * 3.06
    card(x, 4.72, 2.94, 2.05, c, t, bsize=11, fill=WHITE)
d.text(0.6, 4.44, 6, 0.25, "What we borrow from each", size=10, font="bold", color=ACCENT)
source("OECD (2025) general-government tax ratios; IMF (n.d.) DataMapper for interest; World Bank (n.d.) WDI and The Daily Star (2026, Nov 23) for NPLs; World Bank (2025a) Global Findex; IMF (2026b); Viet Nam News (2025); PIB (2025); Income Tax Department (n.d.); Profit (2025).")

# ================================================================== 4 TREE: TAX
header("Problem tree 1", "Low revenue starts with what the state gives away and cannot see")
# effects
eff = ["Interest ≈ development budget: Tk 1,344 bn vs Tk 1,434 bn (FY25)",
       "Banks fund the deficit (59% in FY25, 81.5% in FY26), so private credit grows just 4.2%",
       "No buffer against taka or energy shocks; IMF programme exited, tranches withheld"]
d.text(0.6, 1.55, 2, 0.25, "EFFECTS", size=9, font="bold", color=MUTED)
for i, t in enumerate(eff):
    card(0.6 + i * 2.8, 1.8, 2.68, 0.88, None, t, bsize=9.5, fill="#FDF1EF", line="#F1C7C1", pad=0.12)
for i in range(3):
    d.line(1.94 + i * 2.8, 2.98, 1.94 + i * 2.8, 2.72, color=MUTED, lw=1, arrow=True)
d.rect(0.6, 2.98, 8.28, 0.62, grad=(NAVY_DEEP, NAVY_2), radius=0.1)
d.text(0.8, 2.98, 8.0, 0.62, "CORE PROBLEM: tax revenue only 6.8% of GDP (FY25), down from 7.4% in FY18", size=13, color=WHITE, font="bold", valign="m")
d.text(0.6, 3.72, 4, 0.25, "ROOT CAUSES  (★ = the three that matter most)", size=9, font="bold", color=MUTED)
roots = [
    ("★ Exemptions eat the base", "Direct-tax breaks cost 2.39% of GDP, about all direct tax collected. VAT exemptions and reduced rates cost 3.26%. Most are granted by government order (SRO), outside Parliament."),
    ("★ Sales stay invisible", "65% of 11.7 million businesses are unregistered. 8 lakh hold a VAT number; ~5 lakh file. VAT compliance gap 42%. 16,860 billing machines vs a 3 lakh target."),
    ("★ Collection runs on withholding", "Over 85% of income tax is withheld at source. Only 38% of TIN holders file. 22 of 32 TADAT scores are 'D'. Policy and collection sit under one roof."),
]
for i, (t, b) in enumerate(roots):
    x = 0.6 + i * 2.8
    d.line(x + 1.34, 3.97, x + 1.34, 3.62, color=NAVY, lw=1.2, arrow=True)
    card(x, 3.97, 2.68, 2.1, t, b, tsize=10.5, bsize=9, fill=WHITE, line=ACCENT, pad=0.13)
card(0.6, 6.15, 4.08, 0.62, None, "**Also:** cash-heavy retail, where ~80% of small shops' sales are in cash", bsize=9, fill=PANEL, pad=0.1)
card(4.8, 6.15, 4.08, 0.62, None, "**Also:** targets set above capacity (the FY27 NBR target is +45% on FY26 actual)", bsize=9, fill=PANEL, pad=0.1)
d.rect(9.1, 1.55, 3.6, 5.22, fill=PANEL, line=PANEL_LINE, radius=0.14)
d.text(9.3, 1.7, 3.2, 0.3, "Why earlier reforms didn't stick", size=12, font="bold")
d.text(9.3, 2.1, 3.25, 4.6, [
    "**VAT Act 2012** was meant to have one 15% rate. Business lobbying delayed it to 2019 and split it into four rates.",
    "**Tax breaks are invisible.** No full tax-expenditure report was published in FY26, so breaks roll over with no price tag.",
    "**The NBR split** (May 2025) set off a strike, then the ordinance lapsed in 2026.",
    "**IMF revenue targets were missed**, and US$1.3 bn was held back in April 2026.",
    "**Billing machines stalled:** devices without data matching or receipt checks change little (Rwanda, Uruguay).",
], size=9.6, bullet=True, space=6, ls=1.25)
source("Case Exhibit 3; NBR (2026); The Financial Express (2024, Jun 28); World Bank (2024, 2026); IMF (2026a); The Daily Star (2026, Aug 6); TBS (2026, May 5; Nov 11); BB (2026a).")

# ================================================================== 5 TREE: QR
header("Problem tree 2", "Bangla QR's rival is cash, and the jam is at the exit, not the till")
d.rect(0.6, 1.55, 6.6, 2.55, fill=WHITE, line=PANEL_LINE, radius=0.14)
d.text(0.8, 1.66, 6.3, 0.3, "Why a QR sale can cost a shopkeeper more than a cash sale", size=11.5, font="bold")
steps = [("Customer pays by QR", "Merchant fee: 0%\n(since 1 Oct)"), ("Money sits in\nthe shop's wallet", "Settles instantly"),
         ("Wholesaler wants\ncash", "~80% of retail\ntrade is cash"), ("Shop cashes out\nat an agent", "Tk 13–18.50 per\nTk 1,000 (1.3–1.85%)")]
for i, (a, b) in enumerate(steps):
    x = 0.8 + i * 1.6
    d.rect(x, 2.08, 1.4, 0.82, fill=NAVY if i != 3 else RED, radius=0.1)
    d.text(x + 0.06, 2.08, 1.28, 0.82, a, size=9.5, color=WHITE, font="bold", align="c", valign="m", ls=1.15)
    d.text(x, 2.96, 1.4, 0.5, b, size=8.5, color=MUTED, align="c", ls=1.15)
    if i < 3:
        d.line(x + 1.42, 2.49, x + 1.58, 2.49, color=NAVY, lw=1.4, arrow=True)
d.text(0.8, 3.5, 6.2, 0.55, "A cash sale costs nothing and stays invisible to the tax office. The cash-back fraud proved it: a Tk 10,000 fake QR \"payment\" returned Tk 9,815 in cash, cheaper than agent cash-out.", size=9.3, color=INK, ls=1.22)
d.rect(0.6, 4.22, 6.6, 2.55, fill=PANEL, line=PANEL_LINE, radius=0.14)
d.text(0.8, 4.3, 6.3, 0.3, "Average daily Bangla QR value: a mandate-led jump, then a stall", size=11, font="bold")
d.image(os.path.join(CH, "qr_value.png"), 0.95, 4.62, 4.15)
d.text(5.2, 4.75, 1.85, 1.95, ["**Within digital,** the real rival is the wallet loop of send-money plus cash-out.", "P2P: **25.4%** of MFS value", "Merchant pay: **4.2%**", "Merchant cash-out (Tk 8,159 cr) > merchant payments (Tk 6,923 cr)"], size=8.6, space=4, ls=1.2)
d.text(7.45, 1.55, 5.2, 0.3, "How incentives produce the stall", size=12, font="bold")
rows = [["Actor", "Why they hold back"],
        ["Merchants", "Cash is free and invisible. QR adds a cash-out cost and tax visibility; the 'Tk 1,000 VAT' and turnover-tax talk feeds the fear."],
        ["MFS providers", "They earn on cash-out (1.85%) and send-money fees. At zero interchange, QR earns only BB's 0.2% on tickets up to Tk 2,000. Some add friction against rival codes."],
        ["Banks", "Acquirers get 0.1%. Counts were padded with 4–5 codes per merchant; DBBL and IFIC acquired 56% of value at Tk 22,165 average tickets."],
        ["Customers", "No reward for scanning. 22.8% say the shop only takes cash. Only 43% of adults have an account; women trail men by 20 points."],
        ["Regulator", "1% fee floor in July, zero in October, account closures after: whiplash that hurt trust."]]
table(7.45, 1.9, [1.35, 3.9], rows, [0.36, 0.86, 0.9, 0.86, 0.78, 0.66], size=8.8, head_size=9.5)
d.rect(7.45, 6.4, 5.25, 0.37, fill="#FFF6E5", radius=0.06)
d.text(7.6, 6.4, 5.0, 0.37, "**Bottleneck:** the exit to suppliers in cash, plus fear of tax, not the customer's app.", size=9.3, valign="m")
source("BB (2025, 2026a); Prothom Alo (2026, Sep 15; Nov 7); The Daily Star (2026, Aug 11; Sep 14); The Financial Express (2026, Sep 15); TBS (2026, Jul 12); World Bank (2025a). Daily values derived from weekly and monthly BB figures.")

# ================================================================== 6 TAX PACKAGE
header("Tax reform package", "Five base-broadening measures worth 1.6% of GDP by FY29")
rows = [["Measure", "What changes", "FY29 yield", "Who pays more"],
        ["1. Exemption sunset law", "Every tax break needs Parliament, a published cost and a sunset of 3 years or less. Profit holidays become investment allowances. VAT moves to 15% plus one 7.5% rate; basic food stays exempt.", "+0.6% GDP", "Holders of tax holidays (power, zones, capital gains); buyers of non-essential reduced-rate goods"],
        ["2. Data-led VAT compliance", "E-invoicing, starting with wholesalers and distributors. Bank, MFS, utility and land data matched to returns. Risk-based audits. Finish the NBR split.", "+0.4% GDP", "Mid-size traders who under-report; firms bear e-invoicing set-up costs"],
        ["3. Tobacco excise act", "Specific excise per stick, indexed to inflation (IMF recommendation).", "+0.2% GDP", "Smokers (with a health gain)"],
        ["4. Income-tax base", "Withholding becomes refundable advance tax (Finance Act 2026). Pre-filled e-returns from matched data.", "+0.2% GDP", "Landlords, professionals and traders outside the net"],
        ["5. Small-merchant digital regime", "Flat 'Dokan Tax' for micro shops; 3% turnover tax on QR sales vs 4% on cash (slide 10).", "+0.2% GDP", "Newly registered shops: low and predictable"]]
table(0.6, 1.6, [1.75, 3.35, 0.95, 1.95], rows, [0.4, 1.12, 0.84, 0.52, 0.66, 0.66], size=8.9, head_size=9.5)
d.rect(0.6, 5.95, 8.0, 0.78, grad=(NAVY_DEEP, NAVY_2), radius=0.1)
d.text(0.8, 5.95, 7.7, 0.78, "Total: +1.6% of GDP ≈ ^^Tk 1.3 trillion^^ in FY29, in line with the ADB programme's 8.6% FY29 target and the NBR's own 10% goal for FY32", size=11.5, color=WHITE, font="semi", valign="m", accent="#A9BBFD")
d.rect(8.8, 1.6, 3.9, 5.13, fill=PANEL, line=PANEL_LINE, radius=0.14)
d.text(9.0, 1.7, 3.6, 0.3, "Tax revenue path, % of GDP", size=11, font="bold")
d.image(os.path.join(CH, "revenue_path.png"), 8.95, 2.05, 3.6)
d.text(9.0, 5.55, 3.55, 1.1, "Yields are our estimates, sized against tax breaks worth 5.6% of GDP, a 42% VAT compliance gap, and IMF evidence that 0.5 pp a year for three years is achievable.", size=8.6, color=MUTED, ls=1.25)
source("NBR (2025, 2026); World Bank (2024); IMF (2026a); Akitoby et al. (2018); ADB (2026); Das et al. (2023); Bellon et al. (2022). Yields: team estimates, FY29 GDP ≈ Tk 82.6 trillion (10% nominal growth from FY27 budget).")

# ================================================================== 7 ALTERNATIVE
header("Comparing options", "Why not just raise rates? Faster, but it lands on the wrong people")
rows = [["", "Our package: widen the base", "Alternative: raise the rates"],
        ["What it does", "Ends tax breaks, compresses VAT rates, uses data to find unreported sales, taxes tobacco, brings shops in on light terms", "Uniform 15% VAT including food, 2% minimum tax on every company's turnover, higher advance tax at import"],
        ["Yield and speed", "+0.4 pp in FY27, +1.6 pp by FY29; slower to build", "Could raise >1 pp in year one (IMF estimate for the full set: >2% of GDP)"],
        ["Who pays", "Firms enjoying holidays, under-reporting traders, smokers", "Poor households (food VAT); firms that already comply; loss-making firms pay on turnover"],
        ["Production costs", "Rise for some sectors as breaks end; phased over 3 years", "Rise for all importers and manufacturers at once"],
        ["Effect on cash and QR", "Shops gain by going digital (lower rate, safe harbour)", "Higher rates reward hiding sales: shops flee to cash"],
        ["Durability", "Builds a base that keeps paying as the economy grows", "Narrow base stays narrow; pressure for new exemptions returns"],
        ["Politics", "Fits the government's pledge to raise revenue 'not by raising tax rates'", "Breaks that pledge; FBCCI resistance as in 2012–19"]]
table(0.6, 1.6, [2.0, 5.05, 5.05], rows, [0.42] + [0.58] * 7, size=9.6, head_size=10.5)
band(0.6, 6.15, 12.1, 0.62, "We borrow what works from the alternative: VAT rate compression and the tobacco excise are in our plan. We reject taxing food and turnover across the board.", size=11.5)
source("IMF (2026a); The Financial Express (2026, Feb 9) on party manifestos; The Daily Star (2017); World Bank (2024).")

# ================================================================== 8 SPENDING
header("Spending choices", "Protect the essentials, fix what leaks, delay what can wait")
sp = [
    ("Interest", "PROTECT", GREEN, ["Pay in full: default would cost far more.", "Cut the bill: shift financing away from banks (81.5% → <40%), lengthen maturities, use concessional and IMF-anchored loans.", "Fix savings certificates so they track market rates."]),
    ("Energy subsidies", "CHANGE", AMBER, ["Households using up to 100 units a month keep lifeline tariffs, plus cash top-ups through wallets.", "Industry and top users move to cost recovery (Tk 10.63 vs Tk 15.16/kWh) over 3 years; the richest 20% get 33% of today's subsidy.", "'No electricity, no pay' renegotiation of capacity payments (Tk 420 bn in FY25).", "Fund 118 domestic gas wells instead of US$30 spot LNG."]),
    ("Bank recapitalization", "CHANGE", AMBER, ["Shareholders and subordinated creditors absorb losses first (Bank Resolution Act 2026); deposits insured to Tk 2 lakh.", "Non-cash recap bonds of up to 0.4% of GDP a year, only after an asset review and a management change.", "An asset company built to sell fast: Malaysia recovered 58%, Indonesia ~25%."]),
    ("Development (ADP)", "PROTECT + DEFER", NAVY, ["Finish high-return projects already under way: gas, grid, ports.", "Protect social protection.", "Defer new starts: the FY27 ADP (Tk 3 trillion) is double what was spent in FY25 (Tk 1.43 trillion)."]),
]
for i, (t, tag, col, body) in enumerate(sp):
    x = 0.6 + i * 3.06
    d.rect(x, 1.55, 2.94, 3.65, fill=WHITE, line=PANEL_LINE, radius=0.12)
    d.text(x + 0.15, 1.66, 2.6, 0.3, t, size=12, font="bold")
    d.rect(x + 0.15, 2.0, 0.2 + 0.075 * len(tag), 0.26, fill=col, radius=0.05)
    d.text(x + 0.15, 2.0, 0.2 + 0.075 * len(tag), 0.26, tag, size=8.5, color=WHITE, font="bold", align="c", valign="m")
    d.text(x + 0.15, 2.36, 2.68, 2.8, body, size=8.9, bullet=True, space=4, ls=1.22)
# allocation bar
d.text(0.6, 5.3, 8, 0.28, "Where the 2.0% of GDP in new fiscal space goes by FY29 (1.6 from revenue + 0.4 from energy savings)", size=10.5, font="bold")
alloc = [("Lower deficit 0.9", 0.9, NAVY), ("Social protection & lifeline 0.4", 0.4, ACCENT), ("Priority ADP incl. gas 0.4", 0.4, "#7F97FC"), ("Bank resolution 0.25", 0.25, "#A9BBFD"), ("QR & NBR 0.05", 0.05, MUTED)]
xx = 0.6
for lab, v, c in alloc:
    w = 12.1 * v / 2.0
    d.rect(xx, 5.63, w, 0.42, fill=c)
    if w > 1.2:
        d.text(xx + 0.08, 5.63, w - 0.1, 0.42, lab, size=8.8, color=WHITE if c in (NAVY, ACCENT, "#7F97FC", MUTED) else INK, font="bold", valign="m")
    xx += w
d.text(11.25, 6.07, 1.45, 0.25, "QR & NBR 0.05", size=8, color=MUTED, align="r")
fx = [("Households", "Lifeline tariffs and +0.4% of GDP in transfers"), ("Growth", "Steadier gas and power; cheaper credit"), ("Borrowing", "About Tk 740 bn less in FY29"), ("Private credit", "Banks lend to firms, not the state")]
for i, (a, b) in enumerate(fx):
    d.text(0.6 + i * 2.75, 6.3, 2.7, 0.5, f"**{a}:** {b}", size=9.2, ls=1.2)
source("World Bank (2026); Prothom Alo (2026, Jan 27); The Daily Star (2026, Sep 26); IMF (2026a); BSS (2026); Laeven & Valencia (2018); Klingebiel (2000); Yale Program on Financial Stability (n.d.). Allocation: team estimates.")

# ================================================================== 9 QR MODEL
header("Bangla QR model", "Make digital cheaper than cash, and pay providers to keep it so")
d.rect(0.6, 1.55, 6.05, 3.55, fill=WHITE, line=PANEL_LINE, radius=0.14)
d.text(0.8, 1.66, 5.7, 0.3, "Fee and incentive design", size=12, font="bold")
fees = [["Payment", "Merchant pays", "Who funds providers"],
        ["Small tickets (≤ Tk 2,000) at micro shops", "0%", "Budget pool: issuer 0.20% + acquirer 0.10%; tapers to zero by FY30"],
        ["Larger tickets, or shops > Tk 50 lakh turnover", "MDR capped at 0.6% (cards avg ~1.6%)", "Interchange 0.3% to issuer; NPSB switch fee 0.05%"],
        ["Shop pays its supplier by QR (B2B)", "0% up to Tk 5 lakh a month", "Budget offset; wholesalers onboarded first"],
        ["Shop sweeps wallet to its own bank account", "Free via NPSB", "Agent cash-out of QR takings stays at normal price"]]
table(0.78, 2.02, [2.1, 1.55, 2.05], fees, [0.36, 0.66, 0.66, 0.56, 0.56], size=8.7, head_size=9)
d.text(0.8, 4.88, 5.7, 0.22, "The last two rows remove the reason to cash out and kill the cash-back arbitrage.", size=8.6, color=ACCENT, font="bold")
d.rect(0.6, 5.22, 6.05, 1.55, fill=PANEL, line=PANEL_LINE, radius=0.14)
d.text(0.8, 5.3, 5.7, 0.3, "Safeguards against misuse", size=11.5, font="bold")
d.text(0.8, 5.62, 2.8, 1.15, ["One merchant ID per NID or BIN (ends 4–5 codes each)", "Flags: >3 payments a minute, night spikes, outsized tickets"], size=8.8, bullet=True, space=3, ls=1.2)
d.text(3.7, 5.62, 2.85, 1.15, ["New shops: 30-day settlement cap", "Incentive clawback; no ticket splitting; fines for blocking rival QR codes"], size=8.8, bullet=True, space=3, ls=1.2)
d.text(6.9, 1.55, 5.8, 0.3, "Every party ends up better off", size=12, font="bold")
gain = [("Merchants", "No fee on small sales, no cost to pay suppliers digitally, instant settlement, and a sales record that unlocks credit."),
        ("Customers", "Free to pay; each QR payment is a ticket in a monthly receipt lottery; refunds within 24 hours."),
        ("MFS providers & banks", "Paid interchange on larger tickets and a funded pool on small ones, plus float, lending and data revenue, and less cash to handle."),
        ("Government & BB", "Recorded sales for the tax net. Cash costs the economy 3.24% of GDP; digital payments 0.11% (BB, 2026).")]
for i, (a, b) in enumerate(gain):
    y = 1.92 + i * 1.07
    d.rect(6.9, y, 5.8, 0.97, fill=WHITE, line=PANEL_LINE, radius=0.1)
    d.rect(6.9, y, 0.09, 0.97, fill=ACCENT)
    d.text(7.15, y + 0.1, 5.45, 0.28, a, size=11, font="bold")
    d.text(7.15, y + 0.38, 5.45, 0.58, b, size=9.2, ls=1.2)
d.text(6.9, 6.25, 5.8, 0.52, "Precedents: Indonesia's QRIS charges 0% on micro tickets up to Rp500,000 (43 million merchants); India's budget pays UPI's zero-fee gap.", size=8.8, color=MUTED, ls=1.22)
source("The Daily Star (2026, Aug 11; Sep 14); BB (2026a); Prothom Alo (2026, Sep 15); Bisnis.com (2024); Kontan (2026); PIB (2025); Naritomi (2019). Fee levels and caps: team proposal.")

# ================================================================== 10 SHOPKEEPER
header("Small merchants", "Going digital must leave a shopkeeper better off")
c3 = [
    ("Tax that rewards the record", [
        "**Law first:** 'no tax on payments' written into the Finance Act. Ghana's mobile-money levy hit 11% of target; a false Pix-tax rumour cut use 15% in two weeks.",
        "**Fresh start:** no back-tax for shops that join QR within 24 months.",
        "**Under Tk 30 lakh:** one flat annual Dokan Tax with the trade licence; no VAT returns.",
        "**Tk 30–50 lakh:** turnover tax 3% on QR sales, 4% on cash.",
        "**Income tax:** presumed profit 6% of digital receipts, 8% of cash (India's 44AD).",
        "**Privacy:** below Tk 50 lakh, NBR sees annual turnover bands, not transactions. VAT number issued automatically at QR sign-up."]),
    ("Trust and habit, beyond ads", [
        "**Bazaar champions:** market committee members and agents earn Tk 200 per shop still active after 90 days, not per sign-up.",
        "**Supplier pull:** distributors (FMCG, pharma) give faster stock credit to shops that pay by QR.",
        "**Women first:** onboarding through microfinance groups, where the 20-point gender gap is widest.",
        "**Learn in the app:** Bangla voice guides; haat-day demos on checking a payment.",
        "**Safety net:** 24-hour reversal guarantee and a BB complaints line.",
        "**Allowances into wallets** that can pay QR. In Mexico, government cards pushed shops to adopt."]),
    ("A sales record that opens credit", [
        "**Digital Sales Passport:** with the shop's consent, six months of QR sales go to lenders through the credit bureau.",
        "**Proven at home:** City Bank–bKash nano-loans passed Tk 10,000 cr with defaults under 1%; BRAC Bank–bKash merchant loans launched Sep 2026.",
        "**Proven abroad:** in India, cashless sales predict lower default; state banks sanctioned ₹52,300 cr on digital footprints.",
        "**First loans** backed by BB's credit guarantee (80% cover), with Tk 5 bn of new capital.",
        "Closes part of the US$2.8 bn MSME finance gap (IFC)."]),
]
for i, (t, body) in enumerate(c3):
    x = 0.6 + i * 4.1
    d.rect(x, 1.55, 3.9, 4.45, fill=WHITE, line=PANEL_LINE, radius=0.14)
    d.rect(x, 1.55, 3.9, 0.5, grad=(NAVY_DEEP, NAVY_2), radius=0.14)
    d.rect(x, 1.85, 3.9, 0.2, fill=NAVY_2)
    d.text(x + 0.18, 1.55, 3.6, 0.5, t, size=12, color=WHITE, font="bold", valign="m")
    d.text(x + 0.18, 2.18, 3.56, 3.78, body, size=10.2, bullet=True, space=5, ls=1.22)
band(0.6, 6.1, 12.1, 0.68, "Example: a grocer with Tk 40 lakh in sales who moves them all to QR pays ^^Tk 1.2 lakh^^ in turnover tax instead of Tk 1.6 lakh, faces no back-tax, and after six months can borrow against the record.", size=11.5)
source("Diouf et al. (2023); Folha de Pernambuco (2025); Income Tax Department (n.d.); Higgins (2024); TBS (2026, Jul 12); The Financial Express (2026, Sep 7); Ghosh et al. (2026); Tribune India (2026); IFC via The Financial Express (2023). Rates and thresholds: team proposal.")

# ================================================================== 11 TOGETHER
header("One plan", "Payments widen the tax base; tax design keeps shops digital")
cx, cy, R = 3.6, 4.25, 2.0
import math
nodes = [("Shop takes QR", "free on small sales;\nfree to pay suppliers"),
         ("Sales are recorded", "QR + supplier\ne-invoices"),
         ("Light, predictable tax", "3% vs 4%; fresh start;\nDokan Tax"),
         ("Revenue grows", "+0.2% GDP from shops;\n+0.4% from data-led VAT"),
         ("Gains fund the loop", "incentive pool, lottery,\ncredit guarantee")]
pos = []
for i in range(5):
    a = math.radians(90 - i * 72)
    pos.append((cx + R * math.cos(a), cy - R * math.sin(a)))
for (t, s_), (x, y) in zip(nodes, pos):
    d.rect(x - 1.0, y - 0.5, 2.0, 1.0, fill=NAVY, radius=0.14)
    d.text(x - 0.95, y - 0.42, 1.9, 0.3, t, size=10.5, color=WHITE, font="bold", align="c")
    d.text(x - 0.95, y - 0.1, 1.9, 0.6, s_, size=8.6, color="#C9D3FB", align="c", ls=1.15)
def _edge(ux, uy):
    return min(1.0 / abs(ux) if ux else 99, 0.5 / abs(uy) if uy else 99)
for i in range(5):
    x1, y1 = pos[i]; x2, y2 = pos[(i + 1) % 5]
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    t1 = _edge(ux, uy) + 0.06; t2 = _edge(ux, uy) + 0.08
    d.line(x1 + ux * t1, y1 + uy * t1, x2 - ux * t2, y2 - uy * t2, color=ACCENT, lw=2.2, arrow=True)
d.text(cx - 0.9, cy - 0.05, 1.8, 0.6, "Every\nSale Counts", size=14, font="display", color=NAVY, align="c", ls=1.05)
d.rect(6.75, 1.55, 5.95, 2.05, fill=WHITE, line=PANEL_LINE, radius=0.14)
d.text(6.95, 1.65, 5.6, 0.3, "The numbers line up", size=12, font="bold")
d.text(6.95, 2.0, 5.6, 1.6, ["Payments measures cost about **Tk 11.5 bn a year** (pool 5, lottery 3, supplier offset 2, champions 1.5).",
                            "Revenue they help unlock by FY29: **Tk 165 bn** from shops (0.2% of GDP), plus a share of **Tk 330 bn** from data-led VAT.",
                            "Roughly **Tk 14 back for every Tk 1** spent, before counting the cheaper cash cycle."], size=10.5, bullet=True, space=5, ls=1.22)
d.rect(6.75, 3.72, 5.95, 3.05, fill=PANEL, line=PANEL_LINE, radius=0.14)
d.text(6.95, 3.82, 5.6, 0.3, "What could break the loop, and the fix", size=12, font="bold")
br = [["Risk", "Fix in our plan"],
      ["Fear the tax office", "Legal safe harbour, band-only data, lower rate on QR"],
      ["Cost to get cash out", "Free supplier QR and free bank sweeps"],
      ["Fake 'payments'", "Anomaly rules, one ID per shop, clawback"],
      ["Providers lose interest", "Paid interchange above Tk 2,000"],
      ["Records but no extra tax (Uruguay)", "Pair QR with supplier e-invoices and data matching, not incentives alone"]]
table(6.93, 4.2, [2.05, 3.55], br, [0.32, 0.4, 0.4, 0.4, 0.4, 0.5], size=8.8, head_size=9)
source("Das et al. (2023): e-payments raised reported sales ~5%; Naritomi (2019): consumer receipts raised reported retail revenue 21%; Brockmeyer & Sáenz Somarriba (2025); Bellon et al. (2022). Costs and yields: team estimates.")

# ================================================================== 12 COST
header("Cost and financing", "Every measure has a price tag and a payer, and the plan lowers borrowing")
rows = [["Measure", "Cost (Tk bn)", "Basis", "Paid from"],
        ["NBR systems: e-invoicing, data matching, risk audit", "~2.5 / yr (10 over FY27–30)", "World Bank SITA sub-project, Tk 1,009 cr", "World Bank loan (approved 2025)"],
        ["Bangla QR small-ticket pool", "~5 / yr at scale", "0.3% on ~Tk 1.7 trillion of small tickets (est.)", "Budget line from new VAT; replaces BB's Tk 100 cr fund"],
        ["Receipt lottery + supplier-QR offset", "~5 / yr", "Capped prize pool (3) + B2B offset (2), est.", "Same budget line"],
        ["Bazaar champions and literacy", "~1.5 / yr", "Tk 200 × ~4 m active shops + training, est.", "Same budget line"],
        ["Credit guarantee capital", "5 (one-off)", "BB scheme, 80% cover", "BB and budget"],
        ["Social protection and lifeline top-ups", "~330 (0.4% GDP, FY29)", "Sized on the bottom 40%'s share of the energy subsidy", "Revenue gains and subsidy savings"],
        ["Domestic gas wells (118)", "~56 / yr", "Scaled from the 100-well plan (Tk 190.5 bn)", "ADP: deferred new starts"],
        ["Bank resolution", "≤ 0.4% GDP / yr in bonds", "Shortfall ~5% of GDP; Sammilito ~0.5%", "Non-cash bonds; cash cost is the interest"]]
table(0.6, 1.55, [2.75, 1.65, 2.75, 2.3], rows, [0.38] + [0.5] * 8, size=8.6, head_size=9)
d.rect(10.25, 1.55, 2.45, 4.38, fill=PANEL, line=PANEL_LINE, radius=0.14)
d.text(10.4, 1.65, 2.2, 0.3, "Who runs Bangla QR?", size=11, font="bold")
d.text(10.4, 2.0, 2.2, 3.9, ["**NPSB** (BB) runs as a cost-recovery utility, with a 0.05% switch fee on tickets above Tk 2,000.",
                             "**Providers** recover costs through MDR on larger tickets.",
                             "**The budget** pays the small-ticket pool until FY30, then it ends."], size=8.9, space=6, ls=1.22)
band(0.6, 6.05, 12.1, 0.72, "Net effect by FY29: +Tk 1.3 trillion in revenue and Tk 0.33 trillion in subsidy savings, against ~Tk 0.9 trillion of new spending. The deficit is ~0.9% of GDP (^^Tk 740 bn^^) lower, and the state's bank borrowing falls.", size=11)
source("World Bank (2025b, 2026); The Financial Express (2024, Oct 14; 2026, Nov 24); IMF (2026a); TBS (2026, Nov 20). Figures in FY27 prices; 'est.' = team assumption.")

# ================================================================== 13 ROADMAP
header("Feasibility", "Who moves first: a three-phase sequence that works within real limits")
ph = [("Now – Mar 2027", "First 100 days", [
    "Parliament: 'no tax on payments' guarantee and fresh-start clause",
    "Revenue Policy and Management Act (NBR split) with job guarantees for staff",
    "MoF publishes the full tax-expenditure statement",
    "BB: one merchant ID, anomaly rules, free supplier QR and bank sweeps",
    "Power Division: lifeline protection announced; no new capacity deals",
    "New IMF programme agreed (Jan–Feb 2027) to anchor the plan"]),
    ("FY28 budget (Jul 2027)", "Legislate and launch", [
    "Exemption sunset law; VAT compressed to 15% + 7.5%",
    "Tobacco excise act; Dokan Tax and 3%/4% turnover rates",
    "QR incentive pool moves onto the budget; receipt lottery starts",
    "Full QR interoperability (BB target, July 2027)",
    "Year 1 of the industrial tariff path; recap bonds with conditions"]),
    ("FY29 – FY30", "Scale and taper", [
    "E-invoicing for all VAT-registered firms",
    "Data matching at scale; risk-based audits",
    "QR incentives taper to zero by FY30",
    "Tariff path completed; fast-sale asset company winds down",
    "Independent review against the triggers on slide 15"])]
for i, (when, what, items) in enumerate(ph):
    x = 0.6 + i * 2.72
    d.rect(x, 1.55, 2.6, 0.62, fill=NAVY if i == 0 else (NAVY_2 if i == 1 else ACCENT), radius=0.1)
    d.text(x + 0.12, 1.58, 2.4, 0.3, when, size=11, color=WHITE, font="bold")
    d.text(x + 0.12, 1.86, 2.4, 0.26, what, size=9, color="#DDE4FF")
    d.rect(x, 2.27, 2.6, 4.5, fill=WHITE, line=PANEL_LINE, radius=0.1)
    d.text(x + 0.12, 2.4, 2.38, 4.3, items, size=9.8, bullet=True, space=6, ls=1.22)
d.rect(8.85, 1.55, 3.85, 5.22, fill=PANEL, line=PANEL_LINE, radius=0.14)
d.text(9.05, 1.65, 3.5, 0.3, "Who acts", size=12, font="bold")
d.text(9.05, 2.0, 3.5, 2.6, ["**MoF / Revenue Policy Division:** exemptions, rates, budget lines",
                            "**NBR (Revenue Management):** e-invoicing, matching, Dokan Tax",
                            "**Bangladesh Bank:** QR rules, NPSB, resolution, credit guarantee",
                            "**BERC, Power Division, Petrobangla:** tariffs, contracts, wells",
                            "**MFS providers and banks; FBCCI; Dokan Malik Samity; MFIs:** delivery"], size=9.6, space=5, ls=1.2)
d.text(9.05, 4.85, 3.5, 0.3, "Real limits we design around", size=11.5, font="bold")
d.text(9.05, 5.17, 3.5, 1.6, ["**Political:** the BNP pledged revenue 'not by raising rates'; base-broadening fits",
                             "**Administrative:** the 2025 NBR strike; staff guarantees come first",
                             "**Fiscal:** incentives are small, capped and sunset"], size=9.4, space=4, ls=1.2)
source("The Daily Star (2026, Dec 2); TBS (2026, Nov 15); bdnews24 (2025) on interoperability by mid-2027; The Financial Express (2026, Feb 9).")

# ================================================================== 14 TENSIONS
header("Trade-offs", "Three tensions in our own plan, and how we limit the harm")
rows = [["Tension", "Who feels it", "How we limit the harm", "Evidence that would change our view"],
        ["Ending tax breaks and moving industrial gas and power to cost recovery helps the budget but raises production costs while credit is scarce",
         "Garments, steel and ceramics; factories with captive power",
         "Phase over 3 years. Swap profit holidays for investment allowances. Tie each tariff step to supply-reliability targets: factories value steady gas pressure more than a low price.",
         "Export orders fall >10% a year for cost reasons, or factory gas hours don't improve: slow the tariff path."],
        ["Using QR data for tax could push shops back to cash, the opposite of what we want",
         "Small shops; MFS providers",
         "Safe harbour in law, band-only data below Tk 50 lakh, a lower rate on QR sales, and never a tax on transactions.",
         "Active QR merchants fall for two quarters after any NBR data step: freeze data use and extend the safe harbour."],
        ["Rescuing banks with public money protects depositors but rewards past bad lending and adds debt",
         "Taxpayers vs depositors",
         "Shareholders lose first, management changes, non-cash bonds only, capped at 0.4% of GDP a year, quick asset sales.",
         "Asset reviews show losses above 10% of GDP: resolve or merge more banks rather than recapitalize them all."]]
table(0.6, 1.55, [3.2, 1.9, 3.7, 3.3], rows, [0.42, 1.12, 0.95, 0.95], size=9.3, head_size=10, valign="m")
band(0.6, 5.2, 12.1, 0.8, "Why this beats the rate-led alternative: it accepts a slower first year in exchange for a base that keeps paying, spares food and compliant firms, and gives small shops a reason to be seen.", size=11.5)
d.text(0.6, 6.15, 12.1, 0.6, "One more tension we accept: zero-fee small tickets cost the budget (~Tk 5 bn a year). Uruguay paid for card rebates and got no VAT gain, so our pool is capped, tied to supplier e-invoicing and ends in FY30.", size=9.6, color=INK, ls=1.25)
source("World Bank (2026); IMF (2026a); Brockmeyer & Sáenz Somarriba (2025); Laeven & Valencia (2018); Klingebiel (2000).")

# ================================================================== 15 INDICATORS
header("Measuring success", "Indicators, targets and the triggers that would change our course")
rows = [["Indicator", "Baseline", "FY27", "FY29", "Trigger to act"],
        ["Tax revenue, % of GDP", "7.0 (FY26e)", "7.2", "8.6", "0.3 pp behind path for 2 quarters"],
        ["Tax-expenditure statement, % of GDP", "~5.6, unpublished", "Published", "≤ 4.5", "No statement: no new breaks"],
        ["Returns filed / TIN holders", "38%", "45%", "60%", "Below 42% in FY27"],
        ["Interest, % of revenue", "31%", "30%", "< 26%", "Above 32%"],
        ["Banks' share of deficit financing", "81.5% (FY26)", "< 60%", "< 40%", "Above 70%"],
        ["Private credit growth", "4.2% (Sep 26)", "7%", "11%", "Below 6% in FY28"],
        ["Active QR merchants (≥ 20 payments/month)", "Not published", "1.5 m", "4 m", "Flat for 2 quarters"],
        ["Merchant payments, % of MFS value", "4.2%", "8%", "15%", "Below 6% in FY28"],
        ["Flagged suspicious QR value", "12% of Nagad Aug value paid 11pm–6am", "< 2%", "< 1%", "Above 3%"],
        ["Energy subsidy, % of GDP", "~1.5 (FY25)", "1.3", "0.9", "Above 1.4"]]
table(0.6, 1.55, [2.75, 1.65, 0.8, 0.8, 1.85], rows, [0.38] + [0.45] * 10, size=8.8, head_size=9)
d.rect(8.6, 1.55, 4.1, 5.22, fill=PANEL, line=PANEL_LINE, radius=0.14)
d.text(8.8, 1.65, 3.8, 0.3, "If shocks return", size=12, font="bold")
d.rect(8.8, 2.02, 3.7, 2.15, fill=WHITE, line=PANEL_LINE, radius=0.1)
d.text(8.95, 2.1, 3.45, 2.05, ["**Taka pressure:** the taka falls more than 5% in a quarter, or reserves drop below 3 months of imports",
                              "Pause household tariff steps; keep the industrial path",
                              "Switch to concessional finance; defer import-heavy projects",
                              "Slow cash into banks; bonds only"], size=9.6, space=5, ls=1.22)
d.rect(8.8, 4.28, 3.7, 1.75, fill=WHITE, line=PANEL_LINE, radius=0.1)
d.text(8.95, 4.36, 3.45, 1.65, ["**Energy prices:** LNG spot above US$20/MMBtu for 2 months, or Brent above US$100",
                               "Smooth the fuel formula; top up cash transfers through wallets",
                               "Speed up domestic wells; pay by deferring new ADP, not by bank borrowing"], size=9.6, space=5, ls=1.22)
d.text(8.8, 6.12, 3.8, 0.6, "Through any shock: the tax reforms and QR safeguards stay on. They cost little and build the buffer.", size=9, font="semi", color=NAVY, ls=1.2)
source("Baselines: World Bank (2026); The Daily Star (2026, Aug 6; Sep 14); New Age (2026); BB (2025). Targets and triggers: team proposal.")

# ================================================================== REFERENCES
refs = [
    "Akitoby, B., Baum, A., Hackney, C., Harrison, O., Primus, K., & Salins, V. (2018). Tax revenue mobilization episodes in emerging markets and low-income countries (IMF Working Paper No. 18/234). International Monetary Fund.",
    "Asian Development Bank. (2026). Report and recommendation of the President: Strengthening Economic Management and Governance Program, Subprogram 2 (Project 58020-002). ADB.",
    "Bangladesh Bank. (2025). MFS comparative summary statement, February 2025. https://www.bb.org.bd/en/index.php/financialactivity/mfsdata",
    "Bangladesh Bank. (2026a). The cost of cash study in Bangladesh (Policy Paper PP-2602). https://www.bb.org.bd/pub/research/policypaper/pp-2602.pdf",
    "Bangladesh Bank. (2026b). Monetary policy statement: October–December 2026. https://www.bb.org.bd",
    "Bangladesh Post. (2026, December 3). Gross reserves at $33.93 billion. https://bangladeshpost.net",
    "bdnews24.com. (2025, November 24). Bangladesh eyes full interoperability by mid-2027. https://bdnews24.com/economy/89bd3838a24e",
    "Bellon, M., Dabla-Norris, E., Khalid, S., & Lima, F. (2022). Digitalization to improve tax compliance: Evidence from VAT e-invoicing in Peru. Journal of Public Economics, 210, 104661. https://doi.org/10.1016/j.jpubeco.2022.104661",
    "Bisnis.com. (2024, October 16). Mulai 1 Desember 2024, transaksi QRIS maksimal Rp500.000 bebas biaya. https://ekonomi.bisnis.com",
    "Brockmeyer, A., & Sáenz Somarriba, M. (2025). Electronic payment technology and tax compliance: Evidence from Uruguay's financial inclusion reform. American Economic Journal: Economic Policy, 17(1).",
    "BSS. (2026, May 6). Deposit Protection Act, 2026 enacted. https://www.bssnews.net/news/384747",
    "The Business Standard. (2026, May 5). VAT goes to village: NBR eyes bringing small businesses under coverage. https://www.tbsnews.net",
    "The Business Standard. (2026, July 12). From Tk500 to Tk10,000cr: bKash & City Bank's nano loan. https://www.tbsnews.net",
    "The Business Standard. (2026, November 11). Revenue shortfall exceeds Tk50,000cr in first four months of FY27. https://www.tbsnews.net",
    "The Business Standard. (2026, November 15). Bangladesh hopes to finalise new IMF loan framework by January–February. https://www.tbsnews.net",
    "The Business Standard. (2026, November 20). Capital shortfall at 22 banks exceeds Tk3 lakh crore. https://www.tbsnews.net",
    "The Daily Star. (2017, June 15). New VAT law put on hold for 2 yrs. https://www.thedailystar.net/frontpage/vat-law-put-hold-2-yrs-1425697",
    "The Daily Star. (2026, August 6). Tax return filing rate falls in FY26 to multi-year low. https://www.thedailystar.net",
    "The Daily Star. (2026, August 11). BB waives merchant fees to boost Bangla QR adoption. https://www.thedailystar.net",
    "The Daily Star. (2026, September 14). Suspicious payments shadow Bangla QR transaction boom. https://www.thedailystar.net",
    "The Daily Star. (2026, September 26). 45% of FY27 power, LNG subsidies spent in just 3 months. https://www.thedailystar.net",
    "The Daily Star. (2026, November 23). Default loans swell Tk 20,850cr in three months. https://www.thedailystar.net",
    "The Daily Star. (2026, December 2). NBR split to resolve 50% of tax graft, says finance minister. https://www.thedailystar.net",
    "Das, S., Gadenne, L., Nandi, T., & Warwick, R. (2023). Does going cashless make you tax-rich? Evidence from India's demonetization experiment. Journal of Public Economics, 104907. https://doi.org/10.1016/j.jpubeco.2023.104907",
    "Diouf, A., Ampaabeng, A., Abounabhan, M., & Niesten, H. (2023, February 20). The reduced tax rate on electronic transactions is unlikely to satisfy Ghanaians. International Centre for Tax and Development.",
    "The Financial Express. (2023, November 28). MSMEs in Bangladesh face $2.8b financing gap: IFC. https://thefinancialexpress.com.bd",
    "The Financial Express. (2024, June 28). VAT exemptions cost Tk 1.29tn in 2022. https://thefinancialexpress.com.bd",
    "The Financial Express. (2024, October 14). Petrobangla plans to deploy BAPEX, intensify exploration. https://thefinancialexpress.com.bd",
    "The Financial Express. (2026, February 9). BNP, Jamaat vow deep reforms to boost revenue mobilisation. https://thefinancialexpress.com.bd",
    "The Financial Express. (2026, September 7). BRAC Bank, bKash introduce digital loan for merchants. https://thefinancialexpress.com.bd",
    "The Financial Express. (2026, September 15). Bangla QR misuse raises concerns over MFS sustainability. https://today.thefinancialexpress.com.bd",
    "The Financial Express. (2026, November 24). WB-funded tax reform project undergoes major overhaul. https://thefinancialexpress.com.bd",
    "Folha de Pernambuco. (2025, January 16). Pix: entenda em cinco pontos a crise que levou o governo a revogar norma da Receita. https://www.folhape.com.br",
    "Ghosh, P., Vallée, B., & Zeng, Y. (2026). FinTech lending and cashless payments. Journal of Finance, 81(2), 1053–1101.",
    "Higgins, S. (2024). Financial technology adoption: Network externalities of cashless payments in Mexico. American Economic Review, 114(11), 3469–3512. https://doi.org/10.1257/aer.20201952",
    "Income Tax Department, Government of India. (n.d.). Section 44AD. https://www.incometaxindia.gov.in",
    "International Monetary Fund. (n.d.). IMF DataMapper: World economic outlook, October 2026 [Data set]. https://www.imf.org/external/datamapper",
    "International Monetary Fund. (2026a). Bangladesh: 2025 Article IV consultation (Country Report No. 26/24). IMF.",
    "International Monetary Fund. (2026b). Sri Lanka: IMF completes combined 5th and 6th reviews under the EFF (Press Release No. 26/172).",
    "Klingebiel, D. (2000). The use of asset management companies in the resolution of banking crises (Policy Research Working Paper No. 2284). World Bank.",
    "Kontan. (2026). BI mencatat nilai transaksi QRIS capai Rp164,48 triliun pada Januari 2026. https://keuangan.kontan.co.id",
    "Laeven, L., & Valencia, F. (2018). Systemic banking crises revisited (IMF Working Paper No. 18/206). International Monetary Fund.",
    "Naritomi, J. (2019). Consumers as tax auditors. American Economic Review, 109(9), 3031–3072. https://doi.org/10.1257/aer.20160658",
    "National Board of Revenue. (2025). Medium- and long-term revenue strategy FY2025-26 to FY2034-35. NBR.",
    "National Board of Revenue. (2026). Tax expenditure estimation in the direct tax of Bangladesh, FY2022-23. NBR.",
    "New Age. (2026, August 11). FY26 posts Tk 87,500cr revenue shortfall. https://www.newagebd.net",
    "OECD. (2025). Revenue statistics in Asia and the Pacific 2025. OECD Publishing. https://doi.org/10.1787/6c04402f-en",
    "Press Information Bureau. (2025). Incentive scheme for promotion of low-value BHIM-UPI transactions (P2M), FY2024-25. Government of India.",
    "Profit. (2025, March 24). FBR considering new registration scheme for shopkeepers after Tajir Dost failure. https://profit.pakistantoday.com.pk",
    "Prothom Alo. (2026, January 27). Capacity charge rises to Tk 420bn. https://en.prothomalo.com",
    "Prothom Alo. (2026, September 15). Misuse of Bangla QR: Merchants illegally offering cash-out services. https://en.prothomalo.com",
    "Prothom Alo. (2026, November 7). Why has growth of transactions through Bangla QR stalled? https://en.prothomalo.com/business/local/hfphch3gp4",
    "Tribune India. (2026). PSBs sanction over Rs 52,300 crore in MSME loans via new assessment model. https://www.tribuneindia.com",
    "Viet Nam News. (2025, October). Việt Nam puts an end to lump-sum tax. https://vietnamnews.vn",
    "World Bank. (n.d.). World development indicators [Data set]. https://data.worldbank.org",
    "World Bank. (2024). Bangladesh development update, April 2024: Strengthening domestic resource mobilization. World Bank.",
    "World Bank. (2025a). The Global Findex Database 2025. World Bank. https://www.worldbank.org/en/publication/globalfindex",
    "World Bank. (2025b, June 12). World Bank helps Bangladesh improve governance and public sector performance [Press release]. https://www.worldbank.org",
    "World Bank. (2026). Bangladesh development update, October 2026: Make subsidies and social protection work better for the poor. World Bank.",
    "Yale Program on Financial Stability. (n.d.). Malaysia: Danaharta; Indonesia: IBRA asset management unit. https://ypfs.som.yale.edu",
]
half = (len(refs) + 1) // 2
for part, chunk in enumerate([refs[:half], refs[half:]]):
    d.new_slide()
    d.rect(0.6, 0.42, 1.35, 0.34, fill=NAVY, radius=0.07)
    d.text(0.6, 0.42, 1.35, 0.34, "References", size=10.5, color=WHITE, font="bold", align="c", valign="m")
    d.text(0.6, 0.86, 12, 0.5, f"Reference list (APA 7th edition), {part + 1} of 2", size=20, font="display")
    mid = (len(chunk) + 1) // 2
    for ci, cc in enumerate([chunk[:mid], chunk[mid:]]):
        d.text(0.6 + ci * 6.15, 1.5, 5.95, 5.4 if part == 0 else 4.3,
               [{"t": r, "ls": 1.18} for r in cc], size=7.6, color=INK, space=4.5)
    if part == 1:
        d.rect(0.6, 5.95, 12.1, 0.95, fill=PANEL, line=PANEL_LINE, radius=0.12)
        d.text(0.8, 6.02, 11.7, 0.85, ["**How our team used AI.** The team used Claude (Anthropic) to locate and summarise candidate sources, check arithmetic, and propose early slide layouts and wording. Team members selected the evidence and recommendations, verified the sources and calculations, and remain responsible for the final deck."], size=9, ls=1.25)

warn = d.save(os.path.join(OUT, f"{TEAM}_EconProdigy8.0_{LEADER}.pptx"), os.path.join(OUT, f"{TEAM}_EconProdigy8.0_{LEADER}.pdf"))
print("\n".join(warn) if warn else "no overflow warnings")
print("slides:", len(d.ops))
