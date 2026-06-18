"""第 2 篇配图 2：梯度沿时间反向传播时的衰减与爆炸。

对应正文「为什么 RNN 记不住远处」一节。
横轴是时间间隔（反向传播跨越的步数），纵轴是梯度相对大小（对数刻度）。
不同曲线对应不同的「每步缩放因子」（近似 ‖W‖ 的谱半径）。
输出：assets/02-vanishing-gradient.png
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import ticker
from _style import save

steps = np.arange(0, 31)

series = [
    (0.7, "#c62828", "每步 ×0.7 —— 快速消失"),
    (0.9, "#ef6c00", "每步 ×0.9 —— 缓慢消失"),
    (1.0, "#2e7d32", "每步 ×1.0 —— 勉强守恒"),
    (1.1, "#6a1b9a", "每步 ×1.1 —— 爆炸"),
]

fig, ax = plt.subplots(figsize=(9, 5.2))
for r, color, label in series:
    ax.semilogy(steps, r ** steps, color=color, linewidth=2.4, label=label)

ax.axhline(1.0, color="#bbbbbb", linewidth=1.0, linestyle="--")
ax.set_xlabel("时间间隔（反向传播跨越的步数）", fontsize=12)
ax.set_ylabel("梯度相对大小（对数刻度）", fontsize=12)
ax.set_xlim(0, 30)
ax.set_ylim(1e-5, 1e3)
# 自定义指数刻度，避免 mathtext 字体缺 U+2212（真减号）导致方块
ax.yaxis.set_major_formatter(
    ticker.FuncFormatter(lambda y, _: f"$10^{{{int(round(np.log10(y)))}}}$"))
ax.grid(True, which="both", axis="y", color="#eeeeee", linewidth=0.8)
ax.legend(fontsize=11, loc="upper left", frameon=False)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

save(fig, "../02-vanishing-gradient.png")
