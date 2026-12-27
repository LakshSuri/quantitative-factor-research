import pandas as pd
import matplotlib.pyplot as plt
from experiments import ROOT,SPEC

folder = ROOT/"results/figures"
folder.mkdir(parents=True,exist_ok=True)
for title,key,columns,unit,_ in SPEC:
    d = pd.read_csv(ROOT/f"results/data/{key}.csv")
    fig,ax = plt.subplots(figsize=(10,5.5),layout="constrained")
    for name,color in zip(columns,["#087F75","#C25C27","#45649D","#9767AC"]):
        draw = ax.bar if key in ("exposures","bootstrap") else ax.plot
        draw(d.iloc[:,0],d[name],label=name,color=color)
    ax.set(xlabel=d.columns[0],ylabel=unit,title=title)
    ax.grid(axis="y",alpha=.22)
    ax.legend()
    fig.savefig(folder/(key+".png"),dpi=200)
    plt.close(fig)
