"""第 8 篇配图 1：Tokenization 粒度谱——从字符到子词到词。

同一句话在三种粒度下的切分对比，直观展示序列长度与语义粒度的 tradeoff。
输出：assets/08-tokenization-spectrum.png
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from _style import save, INK

fig, ax = plt.subplots(figsize=(13, 5.5))

# 三种粒度的示例
examples = [
    ("字符级", list("u n b r e a k a b l e".split()),
     "#ef9a9a", "11 个 token，无语义"),
    ("子词级", ["un", "break", "able"],
     "#66bb6a", "3 个 token，形态信息保留"),
    ("词级", ["unbreakable"],
     "#90caf9", "1 个 token，但生僻词 OOV"),
]

y_positions = [4.0, 2.4, 0.8]
cell_h = 0.7
x_start = 1.4          # token 区起点（给左侧标签留足空间）
char_w = 0.34         # 每个字符的近似宽度
min_w = 0.85          # 最小方块宽度
pad_x = 0.18          # 方块内文字左右留白
gap = 0.12


def cell_width(tok):
    return max(min_w, len(tok) * char_w + 2 * pad_x)


for (label, tokens, color, note), y in zip(examples, y_positions):
    # 左侧标签
    ax.text(1.1, y, label, fontsize=13, ha="right", va="center", color=INK)

    # token 方块（宽度随文字长度自适应）
    x = x_start
    for tok in tokens:
        w = cell_width(tok)
        rect = mpatches.FancyBboxPatch(
            (x, y - cell_h / 2), w, cell_h,
            boxstyle="round,pad=0.04",
            facecolor=color, edgecolor="white", linewidth=1.5, alpha=0.85)
        ax.add_patch(rect)
        ax.text(x + w / 2, y, tok, ha="center", va="center",
                fontsize=11, color=INK)
        x += w + gap

    # 右侧注解（紧跟最后一个方块之后留出空隙）
    ax.text(x + 0.25, y, note, fontsize=10.5, ha="left", va="center",
            color="#555555", style="italic")

# 标题
ax.text(1.1, 5.2, "同一个词 \"unbreakable\" 在三种粒度下的切分",
        fontsize=13, ha="left", va="center", color=INK)

# 左侧粒度箭头
ax.annotate("", xy=(0.2, 0.4), xytext=(0.2, 4.4),
            arrowprops=dict(arrowstyle="<->", color="#888888", linewidth=1.5))
ax.text(-0.1, 2.4, "粒\n度", fontsize=11, ha="center", va="center",
        color="#888888")

ax.set_xlim(-0.6, 13.0)
ax.set_ylim(-0.2, 5.8)
ax.axis("off")
ax.set_aspect("equal")
save(fig, "../08-tokenization-spectrum.png")
