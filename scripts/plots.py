"""Generate the five public figures from aggregate tables. Run from the repository root."""
import csv,collections
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import MultipleLocator
from pathlib import Path
import numpy as np
ink='#132E42'; gray='#506477'; fog='#EAF0F3'; teal='#006D71'; red='#B34517'; paper='#FFFFFF'; gold='#FFEDD8'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':ink,'axes.labelcolor':gray,'xtick.color':gray,'ytick.color':gray,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'xtick.major.size':0,'ytick.major.size':0})
def rows(name):return list(csv.DictReader(open(name+'.csv')))
def begin(n,title,sub,h=6):
    f=plt.figure(figsize=(12,h),facecolor=paper)
    f.text(.05,1-.33/h,'GIFFORD 2022   /   EVIDENCE AUDIT                                          '+n,fontsize=10,color=teal,weight='bold')
    f.text(.05,1-.79/h,title,fontsize=21,weight='bold')
    f.text(.05,1-1.1/h,sub,fontsize=12,color=gray)
    return f
def end(f,name,note):
    f.text(.05,.24/f.get_figheight(),note,fontsize=10.4,color=gray)
    f.savefig('figures/'+name+'.png',dpi=160,metadata={'Software':'Gifford audit'})
    plt.close(f)
names=['CNC','BabyBio'];colors=[teal,red];titles=['CNC words','BabyBio sentences at +5 dB SNR']
means=rows('data/means');comp=rows('results/contrasts')
fig=begin('01   /   GROUP MEANS','Mean scores rose from 8 to 12 CIS channels on both tasks','Mean percent correct across ten children. All-on maps used 18–22 available contacts and selected 16 per frame.',6.2)
for i,task in enumerate(names):
    ax=fig.add_axes([.09+i*.47,.21,.397,.53])
    col=colors[i]
    ys=[float(p['percent']) for p in means if p['task']==task and p['analysis']=='main']
    ax.set_title(titles[i],loc='left',pad=11,weight='bold',fontsize=14,color=col)
    ax.axvspan(3.77,4.95,color=fog,zorder=-1)
    ax.set_ylim(0,110);ax.set_xlim(-.24,4.95)
    ax.set_yticks(range(0,101,20),[str(y)+'%' for y in range(0,101,20)],fontsize=10)
    ax.grid(axis='y',color='#D1DFE5',lw=.8);ax.set_axisbelow(True)
    ax.plot(range(4),ys[:4],lw=3.5,marker='o',ms=9,color=col)
    ax.scatter([4.36],ys[-1],s=94,c=col,marker='D')
    for j,y in enumerate(ys):ax.text([0,1,2,3,4.36][j],y+5.4 if j else y-11,f'{y:.1f}',weight='bold',ha='center',color=col,fontsize=12)
    ax.set_xticks([0,1,2,3,4.36],['4','8','12','16','All-on'])
    ax.text(1.5,-17,'Fixed CIS channels',ha='center',color=gray,fontsize=11)
    ax.text(4.36,-17,'16-of-m',ha='center',color=gray,fontsize=11)
end(fig,'means','Source  §§3.1–3.2  •  Printed group means. Lines connect tested CIS maps only. No error bars or individual scores.')
labels=['CIS 8 to 12','CIS 8 to 16','CIS 12 to 16','CIS 16 to all-on 16','All-on 8 to 16 maxima']
def subset(task):return [r for r in comp if r['task']==task and (r['start'],r['end']) in [('C8','C12'),('C8','C16'),('C12','C16'),('C16','M16'),('M8','M16')]]
fig=begin('02   /   CONTRASTS','The size of the gain depends on the comparison','Second minus first map, in percentage points. Each contrast uses the displayed means in its own analysis.',5.95)
ax=fig.add_axes([.26,.17,.655,.53])
ax.set_xlim(0,20.8);ax.set_ylim(-.55,4.55);ax.set_yticks(range(5),labels[::-1]);ax.tick_params(axis='y',pad=12)
ax.set_xticks(range(0,21,4));ax.grid(axis='x',color=fog);ax.set_axisbelow(True)
for i,t in enumerate(names):
    vs=[float(r['pp']) for r in subset(t)]
    x=np.arange(4,-1,-1)+.175-.35*i
    ax.barh(x,vs,height=.286,color=colors[i])
    for y,v in zip(x,vs):ax.text(v+.2,y,f'+{v:.1f}',va='center',weight='bold',color=colors[i],fontsize=11)
    fig.text(.26+.23*i,.738,titles[i],color=colors[i],weight='bold')
end(fig,'contrasts','Source  §§3.1–3.3  •  Descriptive changes. Statistical tests used rationalized arcsine units (RAU).')
fig=begin('03   /   REPORTING','The same comparison can read differently across sections','Tests on RAU. A blank claim is marked with a dash. “No gain” follows the wording in the discussion.',7.6)
ax=fig.add_axes([.04,.12,.92,.66]);ax.axis('off');ax.set_xlim(0,11);ax.set_ylim(-.2,10.9)
for x,s in zip([.05,1.22,4.22,5.62,6.93,8.42,10.08],['Task','Map change','Results','Fig. 2','§4 start','§4.1 / §4.2','§5']):
    ax.text(x,10.25,s,weight='bold',fontsize=11,ha='left' if x<2 else 'center')
for i,t in enumerate(names):
    for j,r in enumerate(subset(t)):
        y=9-i*5-j
        ax.text(.05,y+.4,t if j==0 else '',color=colors[i],weight='bold',fontsize=11,va='center')
        ax.text(1.22,y+.4,labels[j],va='center',fontsize=10.3)
        for k,(x,key) in enumerate(zip([4.22,5.62,6.93,8.42,10.08],['results','figure2','discussion_open','later_discussion','summary'])):
            s=r[key];s={'NS':'ns','.':'–'}.get(s,s)
            kind=0 if s in ['–','plateau'] else 1 if s in ['no','no gain','ns','=0.141'] else 2
            w=[1.34,1.35,1.21,1.67,1.55][k]
            ax.add_patch(Rectangle((x-w/2,y+.005),w,.835,facecolor=['#F3F6F8',gold,'#D7EEE9'][kind]))
            ax.text(x,y+.405,s,ha='center',va='center',color=[gray,red,teal][kind],weight='bold',fontsize=11)
fig.text(.05,.095,'Green indicates reported significance. Orange indicates nonsignificance or no further gain. Stars are copied as printed.',fontsize=10.4,color=gray)
end(fig,'reporting','Source  §§3–5  •  The results column gives p or ns. The figure caption defines ** as p < .01 and * as p < .05.')
fig=begin('04   /   INDIVIDUAL CHANGE','How many scores cleared the upper retest limit?','The dot shows the authors’ count. The line spans plausible counts from reading each panel, including overlap.',5.8)
for i,t in enumerate(names):
    ax=fig.add_axes([.24+.38*i,.215,.315,.49])
    ax.set_title(titles[i],color=colors[i],fontsize=14,weight='bold',loc='left',pad=14)
    ax.set_xlim(-.3,10.3);ax.set_ylim(-.48,4.48)
    ax.set_yticks(range(4,-1,-1),['CIS 8 to 12','CIS 8 to 16','CIS 8 to all-on 8','CIS 8 to all-on 16','All-on 8 to 16 maxima'] if i==0 else ['']*5)
    ax.set_xticks(range(11),fontsize=10,labels=range(11));ax.grid(axis='x',color=fog)
    for j,r in enumerate([x for x in rows('data/fig3') if x['task']==t]):
        y=4-j;l,h=map(int,[r['above_lo'],r['above_hi']])
        ax.plot([l,h],[y,y],color=colors[i],alpha=.45,lw=6,solid_capstyle='round')
        if r['reported']:ax.scatter([int(r['reported'])],[y],s=88,color=colors[i],zorder=5)
    ax.set_xlabel('Children out of 10',fontsize=11,labelpad=6)
end(fig,'individual','Source  §3.3 and Fig. 3  •  Stroke plus 1 point per axis. These ranges describe reading uncertainty. No task-specific count in the last row.')
fig=begin('05   /   CROSS-CHECKS','Statistical checks and citation evidence','Left, two-sided p for the paired maxima tests. Right, judgments on individual claims or unresolved citation links.',6)
fig.text(.05,.72,'Paired p values',weight='bold',fontsize=14)
fig.text(.52,.72,'Citation judgments',weight='bold',fontsize=14)
tails=[p for p in rows('results/tails') if p['test']=='t']
for i,r in enumerate(tails):
    y=.635-i*.224
    fig.text(.05,y,titles[i],weight='bold',color=colors[i],fontsize=12)
    fig.text(.05,y-.057,'Reported p = '+r['printed']+'     Recalculated %.5f'%float(r['grid_low']),fontsize=11)
    fig.text(.05,y-.11,'Approx. range     %.5f to %.5f'%(float(r['display_p_low']),float(r['display_p_high'])),fontsize=11,color=gray)
c=rows('data/citations')
groups=['accurate','partial match','possible condition confusion','overgeneralization','explicit conflict','unverified']
for i,title in enumerate(['Earlier','Later']):
    fig.text(.815+.085*i,.64,title,weight='bold',ha='center',fontsize=11)
for j,k in enumerate(groups):
    y=.56-j*.072
    fig.text(.52,y,k.capitalize(),fontsize=10.5)
    for i,d in enumerate(['backward','forward']):
        n=sum(p['direction']==d and p['verdict']==k for p in c)
        fig.text(.815+.085*i,y,str(n),ha='center',weight='bold',fontsize=11,bbox={'boxstyle':'round,pad=.28','edgecolor':'none','facecolor':('#DEF0EB' if n else '#F6F7F9')})
end(fig,'checks','Sources  §3.3, tails.csv and citations.csv  •  Both printed p intervals intersect recalculated ranges. One paper can contribute several claims.')
