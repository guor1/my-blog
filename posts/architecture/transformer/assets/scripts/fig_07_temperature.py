"""第 7 篇配图 2：温度对 softmax 分布的影响。

同一组 logits，在不同温度 T 下，softmax 输出从「尖锐」到「平坦」。
T→0：接近 one-hot；T=1：正常；T→∞：趋向均匀分布。
输出：assets/07-temperature.png
"""
import numpy as np
import matplotlib.pyplot as plt
from _style import save

logits = np.array([3.0, 1.5, 0.5, -0.5, -1.0])
labels = ["A", "B", "C", "D", "E"]
temps = [0.3, 1.0, 3.0, 10.0]
colors = ["#c62828", "#ef6c00", "#2e7d32", "#1565c0"]
titles = ["$T=0.3$（很尖锐）", "$T=1.0$（标准）", "$T=3.0$（平坦化）", "$T=10.0$（近似均匀）"]

def softmax_t(x, t):
    e = np.exp((x - np.max(x)) / t)
    return e / e.sum()

fig, axes = plt.subplots(1, 4, figsize=(14, 4), sharey=True)

for ax, t, color, title in zip(axes, temps, colors, titles):
    probs = softmax_t(logits, t)
    bars = ax.bar(labels, probs, color=color, width=0.6, alpha=0.8)
    ax.set_title(title, fontsize=11.5, pad=8)
    ax.set_ylim(0, 1.0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for bar, v in zip(bars, probs):
        if v > 0.03:
            ax.text(bar.get_x() + bar.get_width() / 2, v + 0.02,
                    f"{v:.2f}", ha="center", va="bottom", fontsize=9.5)

axes[0].set_ylabel("概率", fontsize=12)
fig.suptitle("同一组 logits，温度越高分布越平坦", fontsize=13, y=1.0)
fig.tight_layout(pad=1.5)
save(fig, "../07-temperature.png")
