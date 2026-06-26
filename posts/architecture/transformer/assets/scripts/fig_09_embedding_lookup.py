"""第 9 篇配图 1：嵌入就是查表。

token ID 作为行索引，从 V×d 的嵌入矩阵里取出对应的一行 d 维向量。
输出：assets/09-embedding-lookup.png
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from _style import save, INK

fig, ax = plt.subplots(figsize=(12, 6))

GREEN = "#2e7d32"
GREEN_L = "#66bb6a"
BLUE = "#1565c0"

# ---- 左：token ID 序列 ----
ids = [3, 1, 4]
id_labels = ["跑", "狗", "吃"]
id_x = 0.5
for k, (tid, lab) in enumerate(zip(ids, id_labels)):
    y = 4.5 - k * 1.2
    rect = mpatches.FancyBboxPatch((id_x, y - 0.35), 1.3, 0.7,
                                   boxstyle="round,pad=0.04",
                                   facecolor="#e3f2fd", edgecolor=BLUE, linewidth=1.5)
    ax.add_patch(rect)
    ax.text(id_x + 0.65, y, f"ID={tid}（{lab}）", ha="center", va="center",
            fontsize=11, color=INK)

ax.text(id_x + 0.65, 5.6, "token ID", ha="center", fontsize=12, color=INK)

# ---- 中：嵌入矩阵 E (V×d) ----
V, d = 5, 6
mat_x, mat_y = 3.6, 1.2
cell_w, cell_h = 0.62, 0.7
rng = np.random.RandomState(0)
vals = rng.uniform(-1, 1, size=(V, d))

for r in range(V):
    for c in range(d):
        # 被查到的行（ID=3,1,4）高亮
        highlight = r in ids
        v = vals[r, c]
        base = GREEN_L if highlight else "#eeeeee"
        alpha = 0.4 + 0.4 * abs(v) if highlight else 0.6
        rect = plt.Rectangle((mat_x + c * cell_w, mat_y + (V - 1 - r) * cell_h),
                             cell_w, cell_h, facecolor=base, alpha=alpha,
                             edgecolor="white", linewidth=1.2)
        ax.add_patch(rect)
        if highlight:
            ax.text(mat_x + c * cell_w + cell_w / 2,
                    mat_y + (V - 1 - r) * cell_h + cell_h / 2,
                    f"{v:.1f}", ha="center", va="center", fontsize=8, color=INK)
    # 行号标注
    ax.text(mat_x - 0.3, mat_y + (V - 1 - r) * cell_h + cell_h / 2,
            f"{r}", ha="right", va="center", fontsize=10, color="#888888")

ax.text(mat_x + d * cell_w / 2, mat_y + V * cell_h + 0.35,
        "嵌入矩阵 $E$  ($V \\times d$)", ha="center", fontsize=12, color=INK)
ax.text(mat_x + d * cell_w / 2, mat_y - 0.45,
        f"$V$={V} 行（词表）　$d$={d} 列（维度）", ha="center", fontsize=10,
        color="#777777")

# ---- 右：取出的向量 ----
out_x = 8.6
for k, tid in enumerate(ids):
    y = 4.5 - k * 1.2
    for c in range(d):
        v = vals[tid, c]
        rect = plt.Rectangle((out_x + c * cell_w, y - 0.35), cell_w, 0.7,
                             facecolor=GREEN_L, alpha=0.4 + 0.4 * abs(v),
                             edgecolor="white", linewidth=1.2)
        ax.add_patch(rect)
        ax.text(out_x + c * cell_w + cell_w / 2, y, f"{v:.1f}",
                ha="center", va="center", fontsize=8, color=INK)

ax.text(out_x + d * cell_w / 2, 5.6, "取出的 $d$ 维向量", ha="center",
        fontsize=12, color=INK)

# ---- 箭头 ----
ax.annotate("", xy=(mat_x - 0.5, 3.3), xytext=(id_x + 1.4, 3.3),
            arrowprops=dict(arrowstyle="-|>", color="#888888", linewidth=1.6))
ax.text((id_x + 1.4 + mat_x - 0.5) / 2, 3.55, "按 ID\n查行", ha="center",
        va="center", fontsize=9.5, color="#666666")

ax.annotate("", xy=(out_x - 0.3, 3.3), xytext=(mat_x + d * cell_w + 0.2, 3.3),
            arrowprops=dict(arrowstyle="-|>", color="#888888", linewidth=1.6))

ax.set_xlim(0, 12.5)
ax.set_ylim(0.3, 6.2)
ax.axis("off")
ax.set_aspect("equal")
save(fig, "../09-embedding-lookup.png")
