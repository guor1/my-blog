"""第 7 篇配图 1：Softmax 把任意实数变成概率分布。

左：原始 logits（可正可负、绝对值大小不一）。
右：经 softmax 后变成非负、和为 1 的概率分布。
输出：assets/07-softmax-transform.png
"""
import numpy as np
import matplotlib.pyplot as plt
from _style import save

logits = np.array([2.0, 1.0, 0.1, -1.0, 3.5])
labels = ["猫", "狗", "鱼", "鸟", "龙"]

def softmax(x):
    e = np.exp(x - np.max(x))
    return e / e.sum()

probs = softmax(logits)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

colors = ["#1565c0", "#42a5f5", "#90caf9", "#ef9a9a", "#c62828"]

# 左：logits
bars1 = ax1.bar(labels, logits, color=colors, width=0.6)
ax1.axhline(0, color="#cccccc", linewidth=0.8)
ax1.set_ylabel("原始分数（logits）", fontsize=12)
ax1.set_title("Softmax 之前：任意实数", fontsize=13)
for bar, v in zip(bars1, logits):
    ax1.text(bar.get_x() + bar.get_width() / 2, v + 0.15,
             f"{v:.1f}", ha="center", va="bottom", fontsize=11)
ax1.set_ylim(-2, 4.5)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

# 右：概率
bars2 = ax2.bar(labels, probs, color=colors, width=0.6)
ax2.set_ylabel("概率", fontsize=12)
ax2.set_title("Softmax 之后：概率分布（非负、和为 1）", fontsize=13)
for bar, v in zip(bars2, probs):
    ax2.text(bar.get_x() + bar.get_width() / 2, v + 0.01,
             f"{v:.3f}", ha="center", va="bottom", fontsize=11)
ax2.set_ylim(0, 0.75)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

# 中间箭头
fig.text(0.5, 0.5, "→ softmax →", ha="center", va="center", fontsize=14, color="#333333")

fig.tight_layout(pad=2.5)
save(fig, "../07-softmax-transform.png")
