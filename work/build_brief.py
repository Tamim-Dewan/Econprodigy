"""Policy brief: Times New Roman 11 pt, 1.5 spacing, justified, APA 7, PDF."""
import os, re
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak, ListFlowable, ListItem, Table, TableStyle, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from xml.sax.saxutils import escape

SUP = "/System/Library/Fonts/Supplemental/"
pdfmetrics.registerFont(TTFont("TNR", SUP + "Times New Roman.ttf"))
pdfmetrics.registerFont(TTFont("TNR-B", SUP + "Times New Roman Bold.ttf"))
pdfmetrics.registerFont(TTFont("TNR-I", SUP + "Times New Roman Italic.ttf"))
pdfmetrics.registerFont(TTFont("TNR-BI", SUP + "Times New Roman Bold Italic.ttf"))
from reportlab import rl_config
rl_config.canvas_basefontname = "TNR"
addMapping("TNR", 0, 0, "TNR"); addMapping("TNR", 1, 0, "TNR-B"); addMapping("TNR", 0, 1, "TNR-I"); addMapping("TNR", 1, 1, "TNR-BI")

TEAM, LEADER = "Team_TTA", "Tamim Dewan Zihad"
NAVY = HexColor("#0A1480"); INK = HexColor("#0B0E35"); MUTED = HexColor("#64688B"); PANEL = HexColor("#E9EEFE")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), f"{TEAM}_EconProdigy8.0_{LEADER}_Policy Brief.pdf")

body = ParagraphStyle("body", fontName="TNR", fontSize=11, leading=16.5, alignment=TA_JUSTIFY, textColor=INK, spaceAfter=6)
h1 = ParagraphStyle("h1", fontName="TNR-B", fontSize=22, leading=26, textColor=NAVY, spaceAfter=4)
sub = ParagraphStyle("sub", fontName="TNR-I", fontSize=12, leading=16, textColor=MUTED, spaceAfter=10)
h2 = ParagraphStyle("h2", fontName="TNR-B", fontSize=14, leading=18, textColor=NAVY, spaceBefore=8, spaceAfter=3)
summ = ParagraphStyle("summ", parent=body, spaceAfter=0)
ref = ParagraphStyle("ref", fontName="TNR", fontSize=11, leading=16.5, leftIndent=0.5 * 2.54 * cm, firstLineIndent=-0.5 * 2.54 * cm, alignment=TA_LEFT, textColor=INK, spaceAfter=4)
ref_heading = ParagraphStyle("ref_heading", parent=h2, alignment=TA_CENTER, spaceBefore=0, spaceAfter=10)
note = ParagraphStyle("note", parent=body, fontSize=11)

COUNTED = []  # text that counts toward the 1,200-word limit


def P(t, st=body, count=True):
    if count:
        COUNTED.append(t)
    return Paragraph(t, st)


def link(url):
    """Render a readable, clickable URL in the reference list."""
    safe = escape(url, {'"': "&quot;"})
    return f'<link href="{safe}"><font color="#103BB3">{safe}</font></link>'


def bullets(items):
    for t in items:
        COUNTED.append(t)
    return ListFlowable([ListItem(Paragraph(t, body), leftIndent=14, value="•") for t in items],
                        bulletType="bullet", start="•", leftIndent=14, bulletFontName="TNR", bulletFontSize=11, bulletColor=NAVY)


story = []
story.append(Paragraph("Every Sale Counts", h1))
story.append(Paragraph("Widening Bangladesh's tax net, spending the gains with care, and moving shop payments to Bangla QR", sub))
story.append(Paragraph(f"Policy brief for the Ministry of Finance and Bangladesh Bank  |  CAL Research  |  {TEAM}  |  {LEADER}  |  December 2026", ParagraphStyle("m", parent=sub, fontName="TNR", fontSize=10, spaceAfter=12)))

# ---- Summary box
COUNTED.append("Summary")
summary = ("Bangladesh is trying to fund more with less. Tax brings in 6.8% of GDP; interest takes 31% of revenue. Private credit growth is 4.5%, the lowest on record "
           "(EconProdigy 8.0, 2026). Cash hides many small-shop sales. Our plan, <b>Every Sale Counts</b>, closes the biggest exemptions, keeps basic support while changing energy and bank rescues, "
           "and makes QR useful for the shop's next payment. By FY29, tax reaches 8.6% of GDP; 0.9% lowers borrowing. A short safe harbour gives small shops time to try digital payments.")
COUNTED.append(summary)
box = Table([[Paragraph("<b>Summary</b>", ParagraphStyle("st", parent=h2, spaceBefore=0, fontSize=13))], [Paragraph(summary, summ)]], colWidths=[A4[0] - 5.08 * cm - 0.2 * cm])
box.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "TNR", 11), ("BACKGROUND", (0, 0), (-1, -1), PANEL), ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                         ("TOPPADDING", (0, 0), (-1, 0), 9), ("BOTTOMPADDING", (0, -1), (-1, -1), 11), ("LINEBEFORE", (0, 0), (0, -1), 3, NAVY)]))
story += [box, Spacer(1, 6)]

story.append(P("Where Bangladesh stands", h2))
story.append(P("Reserves are back to US$33.9 billion (Bangladesh Post, 2026), but fiscal pressure remains. FY26 revenue missed target by Tk 87,500 crore; by October, FY27 was Tk 50,000 crore behind "
               "(New Age, 2026; The Business Standard [TBS], 2026c). In FY25, interest nearly matched development spending (EconProdigy 8.0, 2026). Banks supplied 81.5% of deficit financing in the first eleven months of FY26 "
               "(World Bank, 2026), leaving fewer deposits for private credit."))
story.append(P("Three roots sit behind the tax gap. Exemptions cost 2.39% of GDP in direct tax and another 3.26% through VAT exemptions and reduced rates "
               "(National Board of Revenue [NBR], 2026; The Financial Express, 2024). Many sales never become records: 65% of 11.7 million businesses are unregistered (TBS, 2026d), and only 38% of taxpayer-ID holders file "
               "(The Daily Star, 2026b). Collection relies on withholding and discretion; policy and administration share one roof. The 2012 VAT law was diluted into four rates (The Daily Star, 2017); the NBR split then lapsed after a strike (TBS, 2026a)."))
story.append(P("The QR question starts at the wholesaler, not the checkout. A shop can receive QR money and still need to cash out before paying its supplier. "
               "That exit costs 1.3-1.85%, so a \"free\" QR sale can be more expensive than cash and more visible to the tax office (Bangladesh Bank [BB], 2026). "
               "Fake QR payments returned as cash exposed the same incentive (The Daily Star, 2026a)."))

story.append(P("Recommendation 1: widen the base, not the rates", h2))
story.append(bullets([
    "<b>Start with exemptions.</b> Require parliamentary approval, a published cost and a sunset under three years. Move VAT to 15% plus one 7.5% rate; keep basic food exempt (+0.6% of GDP by FY29, team estimate).",
    "<b>Use data where it can help.</b> Begin e-invoicing with wholesalers; match returns to bank, mobile-money and utility data; finish the NBR split with staff guarantees (+0.4%).",
    "<b>Keep the rest simple.</b> Pass a tobacco excise act, make withholding refundable advance tax and introduce a simple shop tax (+0.6% together).",
]))
story.append(P("Taken together, we estimate an extra 1.6% of FY29 GDP, or Tk 1.3 trillion. That moves the World Bank's roughly 7.0% FY26 baseline towards the ADB programme's 8.6% FY29 target "
               "(Asian Development Bank, 2026; World Bank, 2026). The alternative - a uniform 15% VAT including food plus a 2% turnover tax - would raise money faster, "
               "but it would hit poor households and compliant firms and push more shops into cash."))

story.append(P("Recommendation 2: spend the space with discipline", h2))
story.append(P("There is no painless choice here. Interest must be paid, so financing should move from banks towards concessional loans under an IMF programme. "
               "Households using up to 100 units a month keep lifeline tariffs; industry and the richest users, who receive a third of the subsidy, move to cost recovery over three years (World Bank, 2026). "
               "Renegotiate Tk 420 billion in FY25 capacity payments on a \"no electricity, no pay\" basis and use the savings for domestic gas wells. Shareholders absorb bank losses first; non-cash bonds are capped at 0.4% of GDP a year. "
               "New projects wait. Of the 2.0% of FY29 fiscal space, 0.9% goes to deficit reduction - about Tk 740 billion in FY29 prices - leaving room for firms to borrow."))

story.append(P("Recommendation 3: fix Bangla QR's exit", h2))
story.append(bullets([
    "<b>Remove the cash-out step.</b> Make supplier payments by QR free, starting with wholesalers, so shops can keep the money digital.",
    "<b>Keep small tickets free.</b> Cover payments up to Tk 2,000 at micro shops from a capped pool that ends in FY30. Cap larger-ticket fees at 0.6% so banks and wallets can still earn.",
    "<b>Penalise fake volume.</b> Use one merchant ID per national ID, flag abnormal patterns and claw back wrong incentives.",
    "<b>Build the habit locally.</b> Pay market leaders for shops still active after 90 days, onboard through women's microfinance groups and run a receipt lottery.",
    "<b>Use the record to support good shops.</b> Create a consent-based digital sales passport for lenders. bKash-City Bank nano-loans already exceed Tk 10,000 crore, with defaults under 1% (TBS, 2026b).",
]))
story.append(P("From a merchant's point of view, the tax rule matters more than the QR logo. If switching means an immediate assessment, cash remains safer. "
               "We therefore guarantee no tax on payments, give new digital shops a 24-month fresh start and apply a lower rate to recorded sales. Ghana's failed levy and Brazil's Pix scare show the cost of fear "
               "(Diouf et al., 2023; Folha de Pernambuco, 2025). Shops under Tk 30 lakh pay one flat annual tax; shops of Tk 30-50 lakh pay 3% on QR sales against 4% on cash (Income Tax Department, n.d.). "
               "In India, e-payments raised reported sales by about 5% (Das et al., 2023)."))

cost_heading = P("Cost, financing and sequence", h2)
cost_text = P("These measures are not free, but they are small beside the fiscal gap. At scale, the payments package costs about Tk 11.5 billion a year (team estimate), paid from new VAT revenue; an approved World Bank loan covers NBR's systems. "
              "By FY29, revenue gains and subsidy savings of about Tk 1.65 trillion outweigh new spending of about Tk 0.9 trillion. In the first 100 days, Parliament passes the payment safe harbour and NBR split, "
              "the Ministry of Finance publishes the tax-expenditure statement, and Bangladesh Bank introduces single merchant IDs and free supplier payments. The FY28 budget then legislates the sunset, VAT rates and shop tax.")
story.append(KeepTogether([cost_heading, cost_text]))

story.append(P("Trade-offs we accept", h2))
story.append(P("We are not pretending this plan is painless. Ending tax breaks and raising industrial energy prices help the budget but raise production costs while credit is scarce. We phase both over three years and tie tariff steps to steadier gas supply. "
               "If export orders fall by more than 10% for cost reasons, we slow the tariff path. QR data could also scare shops back to cash; if active merchants decline for two quarters after a data step, we freeze that step."))

story.append(P("Measuring success", h2))
story.append(P("We would call the plan on track when tax revenue reaches 8.6% of GDP by FY29, return filing reaches 60%, banks provide less than 40% of deficit financing, private credit grows 11%, "
               "active QR merchants reach 4 million and merchant payments reach 15% of mobile-money value. If the taka falls more than 5% in a quarter or LNG stays above US$20/MMBtu, we pause household tariff steps and send support through wallets, "
               "funded by deferring new projects rather than borrowing from banks."))

# ---- References (not counted)
story.append(Paragraph("References", ref_heading))
refs = [
    "Asian Development Bank. (2026). <i>Report and recommendation of the President: Strengthening Economic Management and Governance Program, Subprogram 2</i> (Project No. 58020-002).",
    "Bangladesh Bank. (2026). <i>The cost of cash study in Bangladesh</i> (Policy Paper PP-2602). " + link("https://www.bb.org.bd/pub/research/policypaper/pp-2602.pdf"),
    "Bangladesh Post. (2026, December 3). Gross reserves at $33.93 billion. <i>Bangladesh Post</i>. " + link("https://bangladeshpost.net"),
    "Das, S., Gadenne, L., Nandi, T., &amp; Warwick, R. (2023). Does going cashless make you tax-rich? Evidence from India's demonetization experiment. <i>Journal of Public Economics</i>, 104907. " + link("https://doi.org/10.1016/j.jpubeco.2023.104907"),
    "Diouf, A., Ampaabeng, A., Abounabhan, M., &amp; Niesten, H. (2023, February 20). <i>The reduced tax rate on electronic transactions is unlikely to satisfy Ghanaians</i>. International Centre for Tax and Development.",
    "EconProdigy 8.0. (2026). <i>Round 1 case: The first brief - Bangladesh and the cost of recovery: Tax, public spending and digital payments</i> [Case booklet].",
    "Folha de Pernambuco. (2025, January 16). Pix: entenda em cinco pontos a crise que levou o governo a revogar norma da Receita. <i>Folha de Pernambuco</i>. " + link("https://www.folhape.com.br"),
    "Income Tax Department, Government of India. (n.d.). <i>Section 44AD</i>. " + link("https://www.incometaxindia.gov.in"),
    "National Board of Revenue. (2026). <i>Tax expenditure estimation in the direct tax of Bangladesh, FY2022-23</i>.",
    "New Age. (2026, August 11). FY26 posts Tk 87,500cr revenue shortfall. <i>New Age</i>. " + link("https://www.newagebd.net"),
    "The Business Standard. (2026a, April 30). Fresh move to split NBR; nine-member committee formed. <i>The Business Standard</i>. " + link("https://www.tbsnews.net/nbr/fresh-move-split-nbr-nine-member-committee-formed-1425471"),
    "The Business Standard. (2026b, July 12). From Tk500 to Tk10,000cr: The phenomenal rise of bKash and City Bank's nano loan. <i>The Business Standard</i>. " + link("https://www.tbsnews.net"),
    "The Business Standard. (2026c, November 11). Revenue shortfall exceeds Tk50,000cr in first four months of FY27. <i>The Business Standard</i>. " + link("https://www.tbsnews.net"),
    "The Business Standard. (2026d, May 5). VAT goes to village: NBR eyes bringing small businesses under coverage. <i>The Business Standard</i>. " + link("https://www.tbsnews.net"),
    "The Daily Star. (2017, June 15). New VAT law put on hold for 2 yrs. <i>The Daily Star</i>. " + link("https://www.thedailystar.net/frontpage/vat-law-put-hold-2-yrs-1425697"),
    "The Daily Star. (2026a, September 14). Suspicious payments shadow Bangla QR transaction boom. <i>The Daily Star</i>. " + link("https://www.thedailystar.net"),
    "The Daily Star. (2026b, August 6). Tax return filing rate falls in FY26 to multi-year low. <i>The Daily Star</i>. " + link("https://www.thedailystar.net"),
    "The Financial Express. (2024, June 28). VAT exemptions cost Tk 1.29tn in 2022. <i>The Financial Express</i>. " + link("https://thefinancialexpress.com.bd"),
    "World Bank. (2026). <i>Bangladesh development update, October 2026: Make subsidies and social protection work better for the poor</i>.",
]
for r in refs:
    story.append(Paragraph(r, ref))
story.append(Spacer(1, 8))
story.append(Paragraph("<b>AI-use statement.</b> The team used Claude (Anthropic) to locate and summarise candidate sources, check arithmetic, and propose an early draft. Team members selected the evidence and recommendations, verified the citations and calculations against the original sources, and edited the final submission. The team remains responsible for every claim.", note))


def footer(c, doc):
    c.saveState(); c.setFont("TNR", 9); c.setFillColor(MUTED)
    c.drawString(2.54 * cm, 1.4 * cm, f"EconProdigy 8.0  |  Round 1 policy brief  |  {TEAM}")
    c.drawRightString(A4[0] - 2.54 * cm, 1.4 * cm, str(doc.page)); c.restoreState()


doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=2.54 * cm, rightMargin=2.54 * cm, topMargin=2.3 * cm, bottomMargin=2.3 * cm,
                        title="Every Sale Counts: Policy brief", author=f"{TEAM} - {LEADER}")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
text = re.sub(r"<[^>]+>", " ", " ".join(COUNTED)).replace("&amp;", "&")
print("counted words (excl. title, references, AI note):", len(text.split()))
