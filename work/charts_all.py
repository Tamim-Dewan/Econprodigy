from chartkit import *
import numpy as np

# Peers: 4 small horizontal bar panels
countries=['Bangladesh','India','Vietnam','Pakistan','Sri Lanka','Indonesia']
panels=[('Tax revenue, % of GDP (2023)',[7.3,18.5,16.8,10.5,10.0,12.0]),
        ('Interest, % of revenue (2024)',[27.7,24.9,5.1,61.4,56.9,15.2]),
        ('Bank NPL ratio, % (latest)',[33.8,2.1,4.8,5.4,9.9,1.9]),
        ('Paid a merchant digitally, % adults (2024)',[2.8,18.3,51.1,4.3,14.8,13.6])]
fig, axes = plt.subplots(1,4, figsize=(12.2,2.9), sharey=True)
for ax,(t,v) in zip(axes,panels):
    cols=[NAVY if c=='Bangladesh' else LIGHT for c in countries]
    y=np.arange(len(countries))[::-1]
    ax.barh(y,v,color=cols,height=0.62)
    for yi,vi,c in zip(y,v,countries):
        ax.text(vi+max(v)*0.03,yi,f"{vi:g}",va='center',fontsize=9.5,color=NAVY if c=='Bangladesh' else MUTED,fontweight='bold' if c=='Bangladesh' else 'normal')
    ax.set_title(t,fontsize=10.5,loc='left',color=INK,fontweight='bold',pad=8)
    ax.set_xlim(0,max(v)*1.25); ax.set_xticks([]); ax.grid(False)
    ax.spines['bottom'].set_visible(False)
axes[0].set_yticks(np.arange(len(countries))[::-1], countries, fontsize=10)
for lbl in axes[0].get_yticklabels():
    if lbl.get_text()=='Bangladesh': lbl.set_fontweight('bold'); lbl.set_color(NAVY)
fig.subplots_adjust(wspace=0.18)
save(fig,'peers.png')

# Tax expenditure vs collected
fig, ax = plt.subplots(figsize=(5.0,2.6))
labels=['Tax actually collected\n(FY25)','Given away: direct-tax\nexemptions (FY23)','Given away: VAT exemptions\n& reduced rates (2022)']
vals=[6.8,2.39,3.26]; cols=[NAVY,ACCENT,LIGHT]
y=np.arange(3)[::-1]
ax.barh(y,vals,color=cols,height=0.6)
for yi,v in zip(y,vals): ax.text(v+0.12,yi,f"{v:g}% of GDP",va='center',fontsize=10,fontweight='bold',color=INK)
ax.set_yticks(y,labels,fontsize=9.5); ax.set_xlim(0,9.5); ax.set_xticks([]); ax.grid(False); ax.spines['bottom'].set_visible(False)
save(fig,'tax_expenditure.png')

# MFS value breakdown Feb 2025
fig, ax = plt.subplots(figsize=(5.2,2.9))
lab=['Cash-out','Cash-in','Send money (P2P)','Merchant payment','Salary','Utility bills','Government']
val=[31.1,27.8,25.4,4.2,3.1,1.4,0.7]
cols=[MUTED,MUTED,ACCENT,NAVY,LIGHT,LIGHT,LIGHT]
y=np.arange(len(lab))[::-1]
ax.barh(y,val,color=cols,height=0.62)
for yi,v,l in zip(y,val,lab): ax.text(v+0.6,yi,f"{v:g}%",va='center',fontsize=9.5,fontweight='bold' if l=='Merchant payment' else 'normal',color=NAVY if l=='Merchant payment' else INK)
ax.set_yticks(y,lab,fontsize=9.5); ax.set_xlim(0,38); ax.set_xticks([]); ax.grid(False); ax.spines['bottom'].set_visible(False)
for l in ax.get_yticklabels():
    if l.get_text()=='Merchant payment': l.set_fontweight('bold'); l.set_color(NAVY)
save(fig,'mfs_mix.png')

# Bangla QR daily value
fig, ax = plt.subplots(figsize=(5.6,2.9))
cat=['Jan–Apr\n2026','May','Jun','Jul','Sep','Early\nOct','Late\nOct']
val=[7,15,28,37,150,193,170]
cols=[LIGHT,LIGHT,LIGHT,ACCENT,ACCENT,NAVY,NAVY]
x=np.arange(len(cat))
ax.bar(x,val,color=cols,width=0.6)
for xi,v in zip(x,val): ax.text(xi,v+5,f"{v}",ha='center',fontsize=9.5,fontweight='bold',color=INK)
ax.set_xticks(x,cat,fontsize=9); ax.set_yticks([0,50,100,150,200])
ax.set_ylabel('Tk crore per day',fontsize=9)
ax.text(3,62,'1 Jul:\nmandate',ha='center',fontsize=8.5,color=MUTED)
ax.text(5.5,222,'1 Oct: fee scrapped,\ncash-back accounts closed',ha='center',fontsize=8.5,color=MUTED)
ax.set_ylim(0,260)
save(fig,'qr_value.png')

# Revenue path
fig, ax = plt.subplots(figsize=(4.0,3.5))
yrs=['FY18','FY20','FY22','FY24','FY25','FY26','FY27','FY28','FY29']
hist=[7.4,None,None,None,6.8,7.0,None,None,None]
base=7.0
steps={'FY27':[0.15,0.1,0.0,0.0,0.0],'FY28':[0.35,0.25,0.15,0.1,0.1],'FY29':[0.6,0.4,0.2,0.2,0.2]}
names=['Exemption sunset & VAT rates','Data-led VAT compliance','Tobacco excise','Income-tax base','Small-merchant digital regime']
ccols=[NAVY,ACCENT,'#7F97FC',LIGHT,'#D3DCFE']
xh=[0,1.3,2.3]; vh=[7.4,6.8,7.0]
ax.bar(xh,vh,color=MUTED,width=0.6)
for xi,v in zip(xh,vh): ax.text(xi,v+0.12,f"{v}",ha='center',fontsize=9.5,fontweight='bold',color=INK)
for i,yr in enumerate(['FY27','FY28','FY29']):
    xi=3.3+i; bottom=base
    ax.bar(xi,base,color=MUTED,width=0.6,alpha=0.35)
    for j,v in enumerate(steps[yr]):
        if v>0: ax.bar(xi,v,bottom=bottom,color=ccols[j],width=0.6,label=names[j] if yr=='FY29' else None)
        bottom+=v
    ax.text(xi,bottom+0.12,f"{bottom:.1f}",ha='center',fontsize=9.5,fontweight='bold',color=NAVY)
ax.set_xticks([0,1.3,2.3,3.3,4.3,5.3],['FY18','FY25','FY26e','FY27','FY28','FY29'],fontsize=8.5); ax.set_ylim(0,10.2)
ax.legend(frameon=False,fontsize=8.3,loc='upper center',bbox_to_anchor=(0.45,-0.1),ncol=2)
ax.set_ylabel('Tax revenue, % of GDP',fontsize=9)
save(fig,'revenue_path.png')
print('ok')
