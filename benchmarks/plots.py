import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

CAPS = "100 boards, cap: 50,000 nodes or 2 s"

data = pd.read_csv("benchmarks/results.csv")
data["exact"] = data["status"].eq("EXACT") * 100
means = data.groupby("algorithm")[["exact", "error", "nodes_expanded", "time_seconds"]].mean()

def bar_chart(column, title, ylabel, filename):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(means.index, means[column])
    ax.bar_label(bars, fmt="%.1f")
    ax.set(title=f"{title}\n{CAPS}", xlabel="Algorithm", ylabel=ylabel)
    fig.tight_layout()
    fig.savefig(f"benchmarks/{filename}", dpi=150)
    plt.close(fig)

bar_chart("exact", "Exact-match rate", "Boards solved exactly (%)", "exact_rate.png")
bar_chart("error", "Average error", "Mean |value - target|", "avg_error.png")

fig, ax = plt.subplots(figsize=(7, 4.5))
for name, row in means.iterrows():
    ax.scatter(row["nodes_expanded"], row["time_seconds"], s=80, label=name)
ax.set(title=f"Average nodes vs time\n{CAPS}",
       xlabel="Nodes expanded (count)", ylabel="Time (seconds)")
ax.legend()
fig.tight_layout()
fig.savefig("benchmarks/nodes_vs_time.png", dpi=150)

print("Saved 3 charts in benchmarks/")