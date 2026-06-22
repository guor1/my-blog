"""第 5 篇配图 2：路径长度对比——RNN 的 O(n) 链 vs 自注意力的 O(1) 全连接。

对应正文「为什么这套设计能赢」一节。
左：RNN 中第 1 个词要影响第 5 个词，信息得逐跳传 4 步。
右：自注意力中任意两个位置一步直连，且所有连接可并行计算。
输出：assets/05-path-length.png
"""
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
from _style import save

INK = "#222222"
RNN_C = "#c62828"
ATT_C = "#1565c0"


def node(ax, x, y, label, color):
    ax.add_patch(Circle((x, y), 0.34, facecolor=color, edgecolor="none", zorder=3))
    ax.text(x, y, label, ha="center", va="center", color="white", fontsize=12, zorder=4)


fig, (axl, axr) = plt.subplots(1, 2, figsize=(13, 5.2))

xs = [0.5, 2.0, 3.5, 5.0, 6.5]
labels = ["$x_1$", "$x_2$", "$x_3$", "$x_4$", "$x_5$"]

# ---------- 左：RNN 链 ----------
for i, x in enumerate(xs):
    node(axl, x, 1.5, labels[i], "#bbbbbb")
for i in range(len(xs) - 1):
    axl.add_patch(FancyArrowPatch((xs[i] + 0.34, 1.5), (xs[i + 1] - 0.34, 1.5),
                  arrowstyle="-|>", mutation_scale=14, linewidth=2.0, color=RNN_C, zorder=2))
# 高亮 x1→x5 的传播路径
axl.annotate("", xy=(xs[4], 2.4), xytext=(xs[0], 2.4),
             arrowprops=dict(arrowstyle="-|>", color=RNN_C, linewidth=2.0,
                             connectionstyle="arc3,rad=-0.3"))
axl.text(3.5, 3.05, "$x_1$ 影响 $x_5$：要逐跳传 4 步（$O(n)$）", ha="center",
         va="center", fontsize=12, color=RNN_C)
axl.text(3.5, 0.45, "RNN：顺序链，且必须串行计算", ha="center", va="center",
         fontsize=12.5, color=INK)
axl.set_xlim(-0.2, 7.2)
axl.set_ylim(0, 3.5)
axl.axis("off")
axl.set_aspect("equal")

# ---------- 右：自注意力全连接 ----------
import itertools
for i, j in itertools.combinations(range(len(xs)), 2):
    axr.add_patch(FancyArrowPatch((xs[i], 1.5), (xs[j], 1.5),
                  arrowstyle="-", linewidth=1.0, color=ATT_C, alpha=0.35,
                  connectionstyle=f"arc3,rad={-0.25 - 0.06*(j-i)}", zorder=1))
for i, x in enumerate(xs):
    node(axr, x, 1.5, labels[i], ATT_C)
axr.text(3.5, 3.05, "任意两个位置一步直连（$O(1)$）", ha="center",
         va="center", fontsize=12, color=ATT_C)
axr.text(3.5, 0.45, "自注意力：全连接，且所有连接并行计算", ha="center",
         va="center", fontsize=12.5, color=INK)
axr.set_xlim(-0.2, 7.2)
axr.set_ylim(0, 3.5)
axr.axis("off")
axr.set_aspect("equal")

save(fig, "../05-path-length.png")
