"""The planned control comparison and the separate onset estimates."""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np

HERE=Path(__file__).resolve().parent
text=(HERE/'output.txt').read_text().split('\ncombined ')[1]


def numbers(label):
    line=text.split('\n'+label,1)[1].splitlines()[0]
    return np.array([float(x) for x in line.split() if x not in ('/','per','second')])


mse=numbers('control MSE ')
point=numbers('onset ratio (%) ')[:4]
lo,hi=numbers('change in % 95% lower / upper ').reshape(2,4)
names=['Two fitted weights','Last 20 seconds','Earlier 20 seconds','No adjustment']
color=['#006964','#45627b','#45627b','#45627b']
ink='#182e40'
fig=plt.figure(figsize=(11.8,5.45),facecolor='white')
fig.text(.034,.909,'A better baseline still leaves the change after a bout uncertain',
         fontsize=17.4,weight='bold',color=ink)
fig.text(.034,.841,'906 onset–direction pairs across 53 test weeks. Weights were fitted on a different season.',
         fontsize=12,color=ink)
left=fig.add_axes([.224,.248,.29,.43])
right=fig.add_axes([.60,.248,.366,.43])
fig.text(.224,.738,'Times away from bouts',color=ink,weight='bold',size=13)
fig.text(.60,.738,'After slow clicks begin',color=ink,weight='bold',size=13)
for ax in (left,right):
    ax.set_ylim(3.52,-.52)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=8,colors=ink,labelsize=11)
    ax.set_axisbelow(True)
    ax.grid(axis='x',color='#dfe7eb',lw=.9)
left.set_yticks(range(4),names)
left.set_xlim(0,590)
left.set_xticks([0,150,300,450])
left.set_xlabel('Mean squared error (clicks²)',color=ink,labelpad=9,size=11)
right.set_yticks([])
right.set_xlim(-22.5,10.7)
right.set_xticks([-20,-10,0,10])
right.xaxis.set_major_formatter(FuncFormatter(lambda x,_:f'{int(x)}%'.replace('-','−')))
right.axvline(0,c=ink,lw=1.25)
right.set_xlabel('Count relative to expected',color=ink,labelpad=9,size=11)
for i,c in enumerate(color):
    left.barh(i,mse[i],color=c,height=.42)
    left.text(mse[i]+9,i,f'{mse[i]:.1f}',color=c,ha='left',va='center',size=11,weight='bold')
    right.plot([lo[i],hi[i]],[i,i],lw=2.4,color=c,solid_capstyle='round')
    right.scatter(point[i],i,color=c,s=61,zorder=3)
    right.text(point[i],i-.205,f'{point[i]:+.1f}%'.replace('-','−'),color=c,ha='center',
               va='bottom',size=10.5,weight='bold')
fig.text(.034,.052,'Each line covers the middle 95% of 9,999 week resamples. All four estimates allow a change of zero.',
         color=ink,size=11)
fig.savefig(HERE/'counts.png',dpi=134)
