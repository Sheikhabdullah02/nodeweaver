"""Draw the speedup measured on the Azure cluster."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("azure-results.csv")
df["speedup"] = df["seconds"].iloc[0] / df["seconds"]
df["efficiency"] = df["speedup"] / df["processes"] * 100
print(df.round(2).to_string(index=False))
fig, ax = plt.subplots(figsize=(7.5, 4.4))
ax.plot([1, 6], [1, 6], "--", color="#94a3b8", label="Perfect")
ax.plot(df["processes"], df["speedup"], "o-", color="#0e7490", lw=2, label="Measured")
for p, s in zip(df["processes"], df["speedup"]):
    ax.annotate(f"{s:.2f}x", (p, s), textcoords="offset points", xytext=(8, -14))
ax.set(xlabel="Processes, two on each machine", ylabel="Times faster than one process", xticks=[1, 2, 4, 6], ylim=(0, 6.4))
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig("speedup.png", dpi=140)
