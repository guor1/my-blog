"""第 2 篇配图 1：RNN 的循环结构与「按时间展开」。

对应正文「RNN 是怎么处理序列的」一节。
输出：assets/02-rnn-unroll.png
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from _style import save

BLUE = "#1565c0"
BLUE_L = "#64b5f6"
INK = "#222222"
GREY = "#777777"


def cell(ax, x, y, w, h, label, fc=BLUE_L):
    box = FancyBboxPatch((x, y), w, h,
                         boxstyle="round,pad=0.02,rounding_size=0.1",
                         linewidth=0, facecolor=fc)
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            color="white", fontsize=13)


def arrow(ax, p0, p1, color=GREY, rad=0.0, lw=1.8):
    a = FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=16,
                        linewidth=lw, color=color,
                        connectionstyle=f"arc3,rad={rad}")
    ax.add_patch(a)


fig, ax = plt.subplots(figsize=(11, 6))

# ---------- 上半：折叠形式 ----------
cx, cy, w, h = 5.3, 8.3, 1.6, 1.3
cell(ax, cx, cy, w, h, "RNN\n单元")
# 自循环
arrow(ax, (cx + w, cy + h * 0.75), (cx + w, cy + h * 0.25),
      color=BLUE, rad=-1.6, lw=2.0)
ax.text(cx + w + 1.0, cy + h / 2, "隐藏状态\n自我循环", ha="left", va="center",
        fontsize=11, color=BLUE)
# 输入 / 输出
arrow(ax, (cx + w / 2, cy - 0.9), (cx + w / 2, cy))
ax.text(cx + w / 2, cy - 1.15, "输入 $x_t$", ha="center", va="top", fontsize=12)
arrow(ax, (cx + w / 2, cy + h), (cx + w / 2, cy + h + 0.9))
ax.text(cx + w / 2, cy + h + 1.15, "输出 $h_t$", ha="center", va="bottom", fontsize=12)

# ---------- 中间：展开箭头 ----------
arrow(ax, (6.1, 7.0), (6.1, 5.6), color=INK, lw=2.2)
ax.text(6.4, 6.3, "按时间展开", ha="left", va="center", fontsize=12, color=INK)

# ---------- 下半：展开形式 ----------
y0 = 2.6
xs = [1.0, 4.0, 7.0, 10.0]
labels_t = ["$t{=}1$", "$t{=}2$", "$t{=}3$", "$t{=}4$"]
bw, bh = 1.4, 1.2
# 初始状态箭头
arrow(ax, (xs[0] - 1.0, y0 + bh / 2), (xs[0], y0 + bh / 2), color=BLUE)
ax.text(xs[0] - 1.05, y0 + bh / 2 + 0.35, "$h_0$", ha="center", va="bottom",
        fontsize=11, color=BLUE)

for i, x in enumerate(xs):
    cell(ax, x, y0, bw, bh, "RNN")
    # 时间标签
    ax.text(x + bw / 2, y0 - 1.5, labels_t[i], ha="center", va="center", fontsize=11)
    # 输入
    arrow(ax, (x + bw / 2, y0 - 0.9), (x + bw / 2, y0))
    ax.text(x + bw / 2, y0 - 1.05, f"$x_{i+1}$", ha="center", va="top", fontsize=12)
    # 输出
    arrow(ax, (x + bw / 2, y0 + bh), (x + bw / 2, y0 + bh + 0.85))
    ax.text(x + bw / 2, y0 + bh + 1.0, f"$h_{i+1}$", ha="center", va="bottom", fontsize=12)
    # 状态横向传递
    if i < len(xs) - 1:
        arrow(ax, (x + bw, y0 + bh / 2), (xs[i + 1], y0 + bh / 2), color=BLUE, lw=2.0)

ax.text((xs[0] + xs[-1]) / 2 + bw / 2, y0 + bh / 2 + 0.0, "", ha="center")
ax.text(xs[1] + bw, y0 + bh / 2 + 0.4, "隐藏状态沿时间一站站传", ha="center",
        va="bottom", fontsize=10, color=BLUE)

ax.set_xlim(-0.6, 12.4)
ax.set_ylim(0.6, 10.2)
ax.axis("off")
ax.set_aspect("equal")
save(fig, "../02-rnn-unroll.png")
