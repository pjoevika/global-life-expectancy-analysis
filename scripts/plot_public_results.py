"""New portfolio figure: no raw data required."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
data = pd.read_csv(ROOT / "results/model_comparison.csv")
labels = ["Main effects", "Interaction", "Polynomial + interaction"]
fig, (a,b) = plt.subplots(1,2,figsize=(10.8,4.5),layout="constrained")
colors=["#AAB9B8","#7DAAA7","#177B80"]
for ax, values, title, xlabel, lim, fmt in [
    (a,data.adjusted_r_squared,"Model fit","Adjusted R² (higher is better)",(0,1.03),"%.3f"),
    (b,data.press_per_observation,"Leave-one-row-out error","PRESS / n (years²; lower is better)",(0,10.5),"%.2f"),
]:
    bars=ax.barh(labels,values,color=colors,height=.6)
    ax.bar_label(bars,fmt=fmt,padding=5,fontsize=11)
    ax.set_title(title,loc="left",fontweight="bold")
    ax.invert_yaxis()
    ax.set_xlim(*lim)
    ax.set_xlabel(xlabel,fontsize=10)
    ax.spines[["top","right","left"]].set_visible(False)
    ax.tick_params(axis="y",length=0)
    ax.grid(axis="x",alpha=.16)
    ax.set_axisbelow(True)
b.set_yticklabels([])
fig.suptitle("Global life expectancy | Regression model comparison",
             fontweight="bold",fontsize=15)
fig.savefig(ROOT / "assets/figures/model-comparison.png",dpi=180,bbox_inches="tight")
