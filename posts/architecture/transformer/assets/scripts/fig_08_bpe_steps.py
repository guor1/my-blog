"""第 8 篇配图 2：BPE 合并过程示意。

展示从字符序列出发，逐步合并频次最高的相邻对，词表逐渐增长的过程。
输出：assets/08-bpe-steps.png
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from _style import save, INK, GREEN, GREEN_L

fig, ax = plt.subplots(figsize=(12, 7))

# BPE 合并步骤
steps = [
    ("初始", ["n", "e", "w", "e", "r"], None, "词表: {n, e, w, r, ...}"),
    ("第 1 步", ["n", "ew", "e", "r"], "(e,w)→ew  频次最高", "词表 +  ew"),
    ("第 2 步", ["new", "e", "r"], "(n,ew)→new", "词表 +  new"),
    ("第 3 步", ["new", "er"], "(e,r)→er", "词表 +  er"),
    ("第 4 步", ["newer"], "(new,er)→newer", "词表 +  newer"),
]

y_start = 6.0
y_step = 1.35
cell_w = 1.0
cell_h = 0.7
gap = 0.12

# 颜色渐变：合并后的 token 用绿色标记
def is_merged(token):
    return len(token) > 1

for i, (label, tokens, rule, vocab_note) in enumerate(steps):
    y = y_start - i * y_step

    # 步骤标签
    ax.text(0.0, y, label, fontsize=12, ha="right", va="center",
            fontweight="bold", color=INK)

    # token 方块
    x_start = 0.4
    for j, tok in enumerate(tokens):
        x = x_start + j * (cell_w + gap)
        color = GREEN_L if is_merged(tok) else "#e0e0e0"
        ec = GREEN if is_merged(tok) else "#bdbdbd"
        rect = mpatches.FancyBboxPatch(
            (x, y - cell_h / 2), cell_w, cell_h,
            boxstyle="round,pad=0.05",
            facecolor=color, edgecolor=ec, linewidth=1.8, alpha=0.85)
        ax.add_patch(rect)
        ax.text(x + cell_w / 2, y, tok, ha="center", va="center",
                fontsize=12, color=INK, fontfamily="monospace")

    # 合并规则说明
    x_rule = x_start + 6 * (cell_w + gap)
    if rule:
        ax.text(x_rule, y + 0.15, rule, fontsize=10, ha="left", va="center",
                color="#c62828")
    ax.text(x_rule, y - 0.2, vocab_note, fontsize=9.5, ha="left", va="center",
            color="#555555")

    # 步骤之间的箭头
    if i < len(steps) - 1:
        ax.annotate("", xy=(2.5, y - cell_h / 2 - 0.15),
                    xytext=(2.5, y - cell_h / 2 - y_step + cell_h / 2 + 0.55),
                    arrowprops=dict(arrowstyle="-|>", color="#888888",
                                    linewidth=1.2))

# 标题
ax.text(0.0, y_start + 1.0,
        "BPE 合并过程（以 \"newer\" 为例）",
        fontsize=14, ha="left", va="center", color=INK)

# 底部说明
ax.text(0.4, y_start - len(steps) * y_step + 0.3,
        "灰色 = 单字符 token　　绿色 = 合并产生的新 token",
        fontsize=10, ha="left", va="center", color="#777777")

ax.set_xlim(-1.5, 11.5)
ax.set_ylim(-1.0, 7.5)
ax.axis("off")
save(fig, "../08-bpe-steps.png")
