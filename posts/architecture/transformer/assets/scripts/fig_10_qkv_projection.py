"""第 10 篇配图 2：同一个输入通过三个投影矩阵产生 Q、K、V。

一个 token 的嵌入向量 x，分别乘以 W^Q / W^K / W^V，得到三个不同视角的向量。
输出：assets/10-qkv-projection.png
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from _style import save, INK

fig, ax = plt.subplots(figsize=(11, 6))

BLUE = "#1565c0"
RED = "#c62828"
GREEN = "#2e7d32"
PURPLE = "#6a1b9a"

# --- 输入 x ---
x_cx, x_cy = 1.5, 3.0
rect = mpatches.FancyBboxPatch((x_cx - 0.8, x_cy - 0.45), 1.6, 0.9,
                               boxstyle="round,pad=0.06",
                               facecolor="#eeeeee", edgecolor=INK, linewidth=2)
ax.add_patch(rect)
ax.text(x_cx, x_cy, "$x$", ha="center", va="center", fontsize=16, color=INK)
ax.text(x_cx, x_cy - 0.85, "token 嵌入", ha="center", fontsize=10.5, color="#555555")

# --- 三个投影 ---
targets = [
    (5.0, "$W^Q$", "$Q$", BLUE, '"我在找什么"', "#e3f2fd"),
    (3.0, "$W^K$", "$K$", RED, '"我能被什么找到"', "#ffebee"),
    (1.0, "$W^V$", "$V$", GREEN, '"我能提供什么"', "#e8f5e9"),
]

out_x = 7.5
for ty, wlabel, olabel, color, desc, fill in targets:
    # 箭头（带投影矩阵标签）
    ax.annotate("", xy=(out_x - 0.9, ty), xytext=(x_cx + 0.85, x_cy),
                arrowprops=dict(arrowstyle="-|>", color=color, linewidth=2.0))
    # 投影矩阵标签（在箭头中间）
    mid_x = (x_cx + 0.85 + out_x - 0.9) / 2
    mid_y = (x_cy + ty) / 2
    ax.text(mid_x, mid_y + 0.12, f"× {wlabel}", ha="center", va="center",
            fontsize=12, color=color,
            bbox=dict(boxstyle="round,pad=0.2", facecolor="white",
                      edgecolor=color, linewidth=1.0))

    # 输出方块
    rect = mpatches.FancyBboxPatch((out_x - 0.8, ty - 0.45), 1.6, 0.9,
                                   boxstyle="round,pad=0.06",
                                   facecolor=fill, edgecolor=color, linewidth=2)
    ax.add_patch(rect)
    ax.text(out_x, ty, olabel, ha="center", va="center", fontsize=16, color=color)
    # 说明
    ax.text(out_x + 1.3, ty, desc, ha="left", va="center", fontsize=10.5,
            color="#555555")

# 标题
ax.text(5.0, 4.6, "同一个输入 $x$ → 三个投影矩阵 → 三种视角",
        ha="center", fontsize=13, color=INK)

ax.set_xlim(0, 11.0)
ax.set_ylim(0, 5.2)
ax.axis("off")
save(fig, "../10-qkv-projection.png")
