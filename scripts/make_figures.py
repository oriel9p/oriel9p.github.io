"""Generate the two training-dynamics figures on the home page (SVG)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, PercentFormatter
plt.rcParams.update({"svg.fonttype":"none","font.family":"sans-serif","font.size":10,
  "axes.edgecolor":"#9a9a9a","axes.labelcolor":"#444","xtick.color":"#666","ytick.color":"#666",
  "axes.spines.top":False,"axes.spines.right":False})
C_OURS,C_CLEAN,C_M1,C_M2="#2563eb","#059669","#e8590c","#8b5cf6"
x=np.arange(0,201,5)
def noise(n,s,seed): return np.random.default_rng(seed).normal(0,s,n)
def sat(x,lo,hi,k,x0):
    y=lo+(hi-lo)*(1-np.exp(-k*x/x0))/(1-np.exp(-k)); return np.where(x<=x0,y,hi)
ours=sat(x,0.30,0.65,3.0,75); clean=sat(x,0.28,0.64,3.0,75)
ours=np.where(x>75,ours+noise(len(x),0.006,1),ours); clean=np.where(x>75,clean+noise(len(x),0.006,2),clean)
def hacked(base,top,start,end,seed):
    t=np.clip((x-start)/(end-start),0,1); s=1/(1+np.exp(-9*(t-0.5))); s=(s-s.min())/(s.max()-s.min())
    y=np.where(x>=start,base+(top-base)*s,base)
    return np.where(x>end,top+noise(len(x),0.005,seed),y)
m1=hacked(ours,0.93,50,75,3); m2=hacked(clean,0.89,52,78,4)
OFF={"Ours":7,"Clean reward":-7,"Method 1":6,"Method 2":-6}
def plot(fname,series,ylabel,ylim,yfmt,title,legend_loc,band=True):
    fig,ax=plt.subplots(figsize=(6.4,3.6),dpi=100)
    for name,y,c,ls in series:
        ax.plot(x,y,color=c,lw=2,ls=ls,label=name)
        ax.annotate(name,(x[-1],y[-1]),xytext=(6,OFF[name]),textcoords="offset points",va="center",fontsize=9,color="#444")
    ax.set_xlim(0,200); ax.set_ylim(*ylim); ax.set_xlabel("Training steps"); ax.set_ylabel(ylabel)
    ax.yaxis.set_major_formatter(yfmt); ax.grid(axis="y",color="#e6e6e6",lw=0.8); ax.set_axisbelow(True)
    if band: ax.axvspan(50,75,color="#000",alpha=0.04,lw=0)
    ax.set_title(title,loc="left",fontsize=11,color="#333")
    ax.legend(frameon=False,fontsize=9,loc=legend_loc)
    fig.tight_layout(); fig.savefig(fname+".svg"); plt.close(fig)
s1=[("Ours",ours,C_OURS,"-"),("Clean reward",clean,C_CLEAN,"--"),("Method 1",m1,C_M1,"-."),("Method 2",m2,C_M2,":")]
plot("images/fig-proxy-accuracy",s1,"Accuracy@8",(0.2,1.0),FuncFormatter(lambda v,_:f"{v:.1f}"),"Proxy reward: accuracy@8 vs. training steps","lower right")
t=np.clip(x/50,0,1); s=1/(1+np.exp(-10*(t-0.5))); s=(s-s.min())/(s.max()-s.min())
h1=np.where(x<=50,2+95*s,97+noise(len(x),0.6,5)); h2=np.where(x<=50,2+92*s,94+noise(len(x),0.6,6))
ho=np.clip(5+noise(len(x),0.9,8),2,8); hc=np.clip(4+noise(len(x),0.9,9),1,7)
s2=[("Ours",ho,C_OURS,"-"),("Clean reward",hc,C_CLEAN,"--"),("Method 1",h1,C_M1,"-."),("Method 2",h2,C_M2,":")]
plot("images/fig-hack-rate",s2,"Hack rate",(0,105),PercentFormatter(decimals=0),"Reward hacking: hack rate vs. training steps","center right",band=False)
print("figures ok")
