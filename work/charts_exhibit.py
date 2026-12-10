from chartkit import *
import numpy as np
yrs=['FY18','FY20','FY22','FY24','FY25']
intr=[418,583,778,1146,1344]; adp=[1195,1554,1861,1952,1434]
bank=[117,793,755,1238,1142]; nonbank=[671,288,397,-24,117]; ext=[256,416,650,746,573]

# 1. interest vs ADP
fig, ax = plt.subplots(figsize=(6.4,2.45))
x=np.arange(len(yrs)); w=0.36
b1=ax.bar(x-w/2, adp, w, color=LIGHT, label='Development programme (ADP)')
b2=ax.bar(x+w/2, intr, w, color=NAVY, label='Interest payments')
for i in range(len(yrs)):
    ax.text(x[i]+w/2+0.03, intr[i]+35, f"{intr[i]:,}", ha='center', fontsize=8.5, color=NAVY, fontweight='bold')
    ax.text(x[i]-w/2-0.03, adp[i]+35, f"{adp[i]:,}", ha='center', fontsize=8.5, color=MUTED)
ax.set_xticks(x, yrs); ax.set_ylim(0,2450); ax.set_yticks([0,500,1000,1500,2000])
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p: f"{int(v):,}"))
ax.legend(frameon=False, loc='upper left', fontsize=9, ncol=2, bbox_to_anchor=(0,1.12))
ax.set_ylabel('BDT billion', fontsize=9)
save(fig,'interest_vs_adp.png')

# 2. deficit financing mix
fig, ax = plt.subplots(figsize=(6.4,2.45))
ax.bar(x, bank, 0.55, color=NAVY, label='Banks')
pos_nb=[max(v,0) for v in nonbank]
ax.bar(x, pos_nb, 0.55, bottom=bank, color=LIGHT, label='Non-bank (savings certificates etc.)')
ax.bar(x, [min(v,0) for v in nonbank], 0.55, color=LIGHT)
ax.bar(x, ext, 0.55, bottom=[b+p for b,p in zip(bank,pos_nb)], color=ACCENT, label='External')
deficit=[1053,1543,1835,2016,1948]; share=[100*b/d for b,d in zip(bank,deficit)]
for i in range(len(yrs)):
    top=bank[i]+pos_nb[i]+ext[i]
    ax.text(x[i], top+40, f"{share[i]:.0f}%", ha='center', fontsize=8.5, color=NAVY, fontweight='bold')
ax.set_xticks(x, yrs); ax.set_ylim(-100,2700)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p: f"{int(v):,}"))
ax.legend(frameon=False, loc='upper left', fontsize=8.5, ncol=3, bbox_to_anchor=(0,1.14))
ax.set_ylabel('BDT billion', fontsize=9)
save(fig,'financing_mix.png')
print(share)
