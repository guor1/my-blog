"""第 2 篇配图 3：LSTM 单元的「细胞状态高速路」与三个门。

对应正文「LSTM：给信息修一条高速路」一节。
重点表达：细胞状态 C 沿顶部近乎不被打断地流过，只受 遗忘门×、输入门+ 两处温和调节，
这条加性通路正是梯度能长距离传递的原因。
输出：assets/02-lstm-cell.png
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
from _style import save

INK = "#222222"
GREY = "#777777"
HIGHWAY = "#2e7d32"
FORGET = "#c62828"
INPUT = "#1565c0"
OUTPUT = "#6a1b9a"


def op(ax, x, y, sym, color):
    c = Circle((x, y), 0.32, facecolor="white", edgecolor=color, linewidth=2.2)
    ax.add_patch(c)
    ax.text(x, y, sym, ha="center", va="center", fontsize=15, color=color)


def gate(ax, x, y, w, h, label, color):
    box = FancyBboxPatch((x, y), w, h,
                         boxstyle="round,pad=0.02,rounding_size=0.08",
                         linewidth=0, facecolor=color)
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            color="white", fontsize=11)


def arrow(ax, p0, p1, color=GREY, lw=2.0, rad=0.0):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=15,
                                 linewidth=lw, color=color,
                                 connectionstyle=f"arc3,rad={rad}"))


fig, ax = plt.subplots(figsize=(11, 6))

# 单元外框
outer = FancyBboxPatch((1.3, 1.4), 9.4, 5.2,
                       boxstyle="round,pad=0.02,rounding_size=0.2",
                       linewidth=1.4, edgecolor="#cccccc", facecolor="#fafafa")
ax.add_patch(outer)

hy = 5.6  # 高速路高度
# 细胞状态高速路（顶部贯穿）
ax.plot([0.2, 11.8], [hy, hy], color=HIGHWAY, linewidth=4.0, zorder=1)
ax.text(0.2, hy + 0.4, "细胞状态 $C_{t-1}$", ha="left", va="bottom",
        fontsize=12, color=HIGHWAY)
ax.text(11.8, hy + 0.4, "$C_t$", ha="right", va="bottom", fontsize=12, color=HIGHWAY)
arrow(ax, (11.0, hy), (11.7, hy), color=HIGHWAY, lw=4.0)

# 高速路上的两处运算：× 遗忘  + 输入
op(ax, 3.4, hy, "×", FORGET)
op(ax, 5.6, hy, "+", INPUT)

# 三个门（底部）
gate(ax, 2.7, 2.0, 1.4, 0.9, "遗忘门 $f_t$\nσ", FORGET)
gate(ax, 4.9, 2.0, 1.4, 0.9, "输入门 $i_t$\nσ", INPUT)
gate(ax, 6.5, 2.0, 1.4, 0.9, "候选 $\\tilde{C}_t$\ntanh", "#90a4ae")
gate(ax, 8.7, 2.0, 1.4, 0.9, "输出门 $o_t$\nσ", OUTPUT)

# 门 → 高速路 的作用线
arrow(ax, (3.4, 2.9), (3.4, hy - 0.32), color=FORGET)
# 输入门与候选先相乘，再加到高速路
op(ax, 5.6, 4.1, "×", INPUT)
arrow(ax, (5.6, 2.9), (5.6, 3.78), color=INPUT)
arrow(ax, (7.2, 2.9), (5.92, 3.95), color="#90a4ae", rad=0.2)
arrow(ax, (5.6, 4.42), (5.6, hy - 0.32), color=INPUT)

# 输出门 → h_t
op(ax, 9.4, 4.1, "×", OUTPUT)
ax.text(9.4, hy + 0.0, "", ha="center")
arrow(ax, (9.4, hy - 0.05), (9.4, 4.42), color=HIGHWAY)   # 取一份细胞状态
ax.text(9.7, 4.9, "tanh", ha="left", va="center", fontsize=10, color="#90a4ae")
arrow(ax, (8.9, 2.9), (9.28, 3.85), color=OUTPUT, rad=0.1)
arrow(ax, (9.4, 3.78), (9.4, 1.7), color=OUTPUT)
ax.text(9.4, 1.5, "输出 $h_t$", ha="center", va="top", fontsize=12, color=OUTPUT)

# 底部输入：h_{t-1}, x_t
ax.text(6.0, 0.85, "输入：$h_{t-1}$ 与 $x_t$（喂给每个门）", ha="center", va="center",
        fontsize=11, color=INK)

# 高速路注解
ax.annotate("这条加性通路几乎不被打断，\n梯度得以长距离传递",
            xy=(7.6, hy), xytext=(6.3, 7.0),
            fontsize=11, color=HIGHWAY, ha="center",
            arrowprops=dict(arrowstyle="-|>", color=HIGHWAY, linewidth=1.6))

ax.set_xlim(-0.2, 12.6)
ax.set_ylim(0.4, 7.6)
ax.axis("off")
ax.set_aspect("equal")
save(fig, "../02-lstm-cell.png")
