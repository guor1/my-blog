"""第 6 篇配图 2：矩阵乘法的「行×列」直觉——批量点积。

注意力的核心运算 QKᵀ 就是一批查询向量和一批键向量之间的批量点积。
用色块可视化：C 的第 (i,j) 格 = A 的第 i 行 · B 的第 j 列。
输出：assets/06-matmul.png
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from _style import save

INK = "#222222"
A_C = "#1565c0"
B_C = "#c62828"
C_C = "#2e7d32"


def matrix_block(ax, x, y, rows, cols, label, color, cell_w=0.6, cell_h=0.5):
    """Draw a matrix as a grid of cells."""
    for r in range(rows):
        for c in range(cols):
            alpha = 0.2 + 0.12 * ((r + c) % 4)
            rect = plt.Rectangle((x + c * cell_w, y - r * cell_h), cell_w, cell_h,
                                 facecolor=color, alpha=alpha, edgecolor="white", linewidth=1.2)
            ax.add_patch(rect)
    # label
    total_w = cols * cell_w
    total_h = rows * cell_h
    ax.text(x + total_w / 2, y + 0.4, label, ha="center", va="center",
            fontsize=13, color=color)
    return total_w, total_h


fig, ax = plt.subplots(figsize=(11, 5))

# A: 4×3
aw, ah = matrix_block(ax, 0.5, 3.5, 4, 3, "$A$  (4×3)", A_C)
# ×
ax.text(0.5 + aw + 0.5, 2.5, "×", fontsize=22, ha="center", va="center", color=INK)
# B: 3×5
bx = 0.5 + aw + 1.0
bw, bh = matrix_block(ax, bx, 3.5, 3, 5, "$B$  (3×5)", B_C)
# =
ax.text(bx + bw + 0.5, 2.5, "=", fontsize=22, ha="center", va="center", color=INK)
# C: 4×5
cx = bx + bw + 1.0
cw, ch = matrix_block(ax, cx, 3.5, 4, 5, "$C$  (4×5)", C_C)

# 高亮说明：C[1,2] = A的第1行 · B的第2列
# 高亮 A 第 1 行
cell_w, cell_h = 0.6, 0.5
for c in range(3):
    rect = plt.Rectangle((0.5 + c * cell_w, 3.5 - 1 * cell_h), cell_w, cell_h,
                         facecolor=A_C, alpha=0.7, edgecolor="white", linewidth=2.0)
    ax.add_patch(rect)
# 高亮 B 第 2 列
for r in range(3):
    rect = plt.Rectangle((bx + 2 * cell_w, 3.5 - r * cell_h), cell_w, cell_h,
                         facecolor=B_C, alpha=0.7, edgecolor="white", linewidth=2.0)
    ax.add_patch(rect)
# 高亮 C[1,2]
rect = plt.Rectangle((cx + 2 * cell_w, 3.5 - 1 * cell_h), cell_w, cell_h,
                     facecolor=C_C, alpha=0.8, edgecolor="white", linewidth=2.5)
ax.add_patch(rect)

# 注解
ax.annotate("$C_{1,2}$ = $A$ 第 1 行 · $B$ 第 2 列（点积）",
            xy=(cx + 2.5 * cell_w, 3.5 - 1.5 * cell_h),
            xytext=(cx + 1.0, 0.4),
            fontsize=11.5, ha="center", color=INK,
            arrowprops=dict(arrowstyle="-|>", color=INK, linewidth=1.4))

ax.text(5.5, -0.4, "$QK^\\top$ 就是这种批量点积：Q 的每一行（查询）和 K 的每一行（键）两两做点积",
        ha="center", va="center", fontsize=11, color="#555555")

ax.set_xlim(-0.1, 11.0)
ax.set_ylim(-0.8, 4.3)
ax.axis("off")
ax.set_aspect("equal")
save(fig, "../06-matmul.png")
