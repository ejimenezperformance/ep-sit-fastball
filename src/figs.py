import json, pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
FD='/usr/share/fonts/truetype/google-fonts/'
for f in ['Poppins-Regular.ttf','Poppins-Bold.ttf','Poppins-SemiBold.ttf']:
    try: fm.fontManager.addfont(FD+f)
    except Exception: pass
plt.rcParams.update({'font.family':'Poppins','text.color':'#F5F3EC','axes.labelcolor':'#C9CED8','xtick.color':'#C9CED8','ytick.color':'#C9CED8'})
NAVY='#0B1B33'; GOLD='#D4A53A'; BLUE='#2A62A8'; CREAM='#F5F3EC'; GREY='#6B7488'
R=json.load(open('results.json')); h=R['H1']['2026']
# Figure 1: league timing
fig=plt.figure(figsize=(10.8,13.5),dpi=100,facecolor=NAVY)
fig.text(0.07,0.93,'EVERYONE SITS FASTBALL',fontsize=40,fontweight='bold',color=CREAM)
fig.text(0.07,0.895,'How MLB swings are timed in 2026, by pitch group (median hitter)',fontsize=17,color='#C9CED8')
ax=fig.add_axes([0.07,0.35,0.86,0.47],facecolor=NAVY)
cats=['Early','On time','Late']; fb=[h['fb']['early'],h['fb']['on_time'],h['fb']['late']]; nf=[h['nf']['early'],h['nf']['on_time'],h['nf']['late']]
x=np.arange(3); w=0.38
b1=ax.bar(x-w/2,[v*100 for v in fb],w,color=BLUE,label='Fastballs'); b2=ax.bar(x+w/2,[v*100 for v in nf],w,color=GOLD,label='Breaking + offspeed')
for bars in (b1,b2):
    for b in bars: ax.text(b.get_x()+b.get_width()/2,b.get_height()+1.2,f'{b.get_height():.0f}%',ha='center',fontsize=22,fontweight='bold',color=CREAM)
ax.set_xticks(x); ax.set_xticklabels(cats,fontsize=22); ax.set_yticks([]); ax.set_ylim(0,88)
for s in ax.spines.values(): s.set_visible(False)
ax.legend(frameon=False,fontsize=18,loc='upper left',labelcolor=CREAM)
fig.text(0.07,0.205,'Hitters are rarely early on a fastball (3%) but early on 42% of swings\nagainst breaking balls and offspeed: they time the fastball and adjust.',fontsize=18,color=CREAM,linespacing=1.5)
fig.text(0.07,0.13,'Adjusting is a skill: a hitter\'s on-time % vs non-fastballs repeats\nfrom one season to the next (r = 0.60 and 0.65).',fontsize=18,color=GOLD,linespacing=1.5)
fig.text(0.07,0.04,'Data: Baseball Savant swing timing (bat tracking), 2024–2026, 325 hitters in 2026.  |  Emerson Performance',fontsize=11,color=GREY)
fig.savefig('fig1_league.png',facecolor=NAVY); plt.close(fig)
# Figure 2: quadrant
d=pd.read_csv('hitter_seasons.csv'); s=d[d.season==2026].copy(); s['lf']=s.late_percent_fb*100; s['en']=s.early_percent_nf*100
fig=plt.figure(figsize=(10.8,13.5),dpi=100,facecolor=NAVY)
fig.text(0.07,0.93,'THE FASTBALL TRADE-OFF',fontsize=40,fontweight='bold',color=CREAM)
fig.text(0.07,0.895,'Each dot is a hitter (2026). Bottom-left = on time to both.',fontsize=17,color='#C9CED8')
ax=fig.add_axes([0.13,0.34,0.80,0.51],facecolor=NAVY)
ax.scatter(s.lf,s.en,s=30,color=BLUE,alpha=0.75,edgecolors='none')
mx,my=s.lf.median(),s.en.median(); ax.axvline(mx,color=GREY,lw=1,ls='--'); ax.axhline(my,color=GREY,lw=1,ls='--')
lab={'Arraez, Luis':(-5.6,-0.4),'Ramírez, José':(1.0,-1.6),'Soto, Juan':(1.0,1.0),'Frelick, Sal':(-1.5,-3.2),'Simpson, Chandler':(0.8,1.2),'Lewis, Royce':(0.8,1.0),'Bichette, Bo':(-5.5,1.8),'Goodman, Hunter':(-7.5,1.5)}
for n,(dx,dy) in lab.items():
    r=s[s.name==n].iloc[0]; ax.scatter(r.lf,r.en,s=70,color=GOLD,zorder=3)
    first=n.split(', ')[1]+' '+n.split(', ')[0]; ax.annotate(first,(r.lf,r.en),(r.lf+dx,r.en+dy),fontsize=14,color=CREAM,fontweight='bold')
ax.set_xlabel('Late vs fastballs (% of swings)',fontsize=17); ax.set_ylabel('Early vs breaking + offspeed (% of swings)',fontsize=17)
ax.tick_params(labelsize=14)
for sp in ['top','right']: ax.spines[sp].set_visible(False)
for sp in ['left','bottom']: ax.spines[sp].set_color(GREY)
fig.text(0.07,0.19,'Hitters who are rarely late on fastballs tend to be early on\nbreaking balls and offspeed (r = −0.27). Few hitters avoid both.',fontsize=18,color=CREAM,linespacing=1.5)
fig.text(0.07,0.11,'But adjusting did not add much to next-season results beyond\nwhat a hitter\'s xwOBA already showed (effect 0.07 SD, 95% CI −0.00 to 0.15).',fontsize=18,color=GOLD,linespacing=1.5)
fig.text(0.07,0.04,'Data: Baseball Savant swing timing + pitch arsenal stats, 2024–2026.  |  Emerson Performance',fontsize=11,color=GREY)
fig.savefig('fig2_tradeoff.png',facecolor=NAVY); plt.close(fig); print('ok')
