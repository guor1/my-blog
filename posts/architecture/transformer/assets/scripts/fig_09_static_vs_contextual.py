"""第 9 篇配图 2：静态嵌入 vs 上下文嵌入。

同一个词 "bank" 在两种语境下：
- 静态嵌入：始终同一个向量（一个点）。
- 上下文嵌入：不同语境给出不同向量（两个不同的点）。
用 2D 散点 + 标注来直观展示。
输出：assets/09-static-vs-contextual.png
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from _style import save, INK

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# ---- 左图：静态嵌入 ----
# 模拟的 2D 嵌入坐标
words_static = {
    "river": (1.2, 3.8),
    "lake": (1.6, 4.3),
    "water": (0.8, 4.0),
    "bank": (2.5, 2.5),   # 只有一个位置
    "money": (4.2, 1.0),
    "account": (4.5, 1.6),
    "finance": (3.8, 0.6),
}

for w, (x, y) in words_static.items():
    color = "#c62828" if w == "bank" else "#1565c0"
    size = 120 if w == "bank" else 50
    ax1.scatter(x, y, s=size, c=color, zorder=3)
    offset = (0.15, 0.15) if w != "bank" else (0.2, -0.3)
    ax1.text(x + offset[0], y + offset[1], w, fontsize=11, color=color)

# 标注困境
ax1.annotate("river bank?\nbank account?\n同一个点!",
             xy=(2.5, 2.5), xytext=(3.2, 3.6),
             fontsize=10, color="#c62828", ha="center",
             arrowprops=dict(arrowstyle="-|>", color="#c62828", linewidth=1.2))

ax1.set_title("静态嵌入（Word2Vec / GloVe）", fontsize=13)
ax1.set_xlim(0, 5.5)
ax1.set_ylim(-0.2, 5.2)
ax1.set_xlabel("维度 1", fontsize=10)
ax1.set_ylabel("维度 2", fontsize=10)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

# ---- 右图：上下文嵌入 ----
words_context = {
    "river": (1.2, 3.8),
    "lake": (1.6, 4.3),
    "water": (0.8, 4.0),
    "bank-1\n(河岸)": (1.8, 3.2),   # river bank 语义
    "bank-2\n(银行)": (3.3, 1.9),    # bank account 语义
    "money": (4.2, 1.0),
    "account": (4.5, 1.6),
    "finance": (3.8, 0.6),
}

bank_keys = ["bank-1\n(河岸)", "bank-2\n(银行)"]
for w, (x, y) in words_context.items():
    is_bank = w in bank_keys
    color = "#c62828" if is_bank else "#1565c0"
    size = 120 if is_bank else 50
    ax2.scatter(x, y, s=size, c=color, zorder=3)
    if is_bank:
        ax2.text(x - 0.25, y, w, fontsize=10, color=color, va="center", ha="right")
    else:
        ax2.text(x + 0.15, y + 0.15, w.split("\n")[0], fontsize=11, color=color)

# 圈出两个聚类
circle1 = mpatches.Ellipse((1.3, 3.9), 2.0, 1.8, alpha=0.08,
                            facecolor="#1565c0", edgecolor="#1565c0",
                            linewidth=1.2, linestyle="--")
circle2 = mpatches.Ellipse((4.1, 1.1), 1.8, 1.8, alpha=0.08,
                            facecolor="#1565c0", edgecolor="#1565c0",
                            linewidth=1.2, linestyle="--")
ax2.add_patch(circle1)
ax2.add_patch(circle2)
ax2.text(0.5, 4.8, "「自然」语义", fontsize=9.5, color="#555555")
ax2.text(3.5, 2.8, "「金融」语义", fontsize=9.5, color="#555555")

ax2.set_title("上下文嵌入（Transformer）", fontsize=13)
ax2.set_xlim(0, 5.5)
ax2.set_ylim(-0.2, 5.2)
ax2.set_xlabel("维度 1", fontsize=10)
ax2.set_ylabel("维度 2", fontsize=10)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

fig.tight_layout(pad=2.0)
save(fig, "../09-static-vs-contextual.png")
