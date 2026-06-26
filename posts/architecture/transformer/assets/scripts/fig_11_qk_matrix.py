"""第 11 篇配图 1：QK^T 得到 n×n 相似度矩阵。

Q (n×d_k) 乘以 K^T (d_k×n) 得到 n×n 的分数矩阵，每个格子是一对 token 的点积。
输出：assets/11-qk-matrix.png
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from _style import save, INK

fig, ax = plt.subplots(figsize=(13, 5.5))

BLUE = "#1565c0"
RED = "#c62828"
GREEN = "#2e7d32"

cell_w, cell_h = 0.7, 0.7
tokens = ["小猫", "坐在", "垫子"]
n = len(tokens)
d_k = 4

# --- Q 矩阵 (n×d_k) ---
q_x, q_y = 0.3, 3.0
ax.text(q_x + d_k * cell_w / 2, q_y + n * cell_h + 0.4,
        "$Q$  ($n \\times d_k$)", ha="center", fontsize=12, color=BLUE)
for r in range(n):
    for c in range(d_k):
        alpha = 0.25 + 0.15 * ((r + c) % 3)
        rect = plt.Rectangle((q_x + c * cell_w, q_y + (n - 1 - r) * cell_h),
                             cell_w, cell_h, facecolor=BLUE, alpha=alpha,
                             edgecolor="white", linewidth=1.2)
        ax.add_patch(rect)
    # 行标签
    ax.text(q_x - 0.15, q_y + (n - 1 - r) * cell_h + cell_h / 2,
            tokens[r], ha="right", va="center", fontsize=10, color="#555555")

# --- × 号 ---
mul_x = q_x + d_k * cell_w + 0.4
ax.text(mul_x, q_y + n * cell_h / 2, "×", fontsize=20, ha="center",
        va="center", color=INK)

# --- K^T 矩阵 (d_k×n) ---
kt_x = mul_x + 0.6
ax.text(kt_x + n * cell_w / 2, q_y + d_k * cell_h + 0.4,
        "$K^\\top$  ($d_k \\times n$)", ha="center", fontsize=12, color=RED)
for r in range(d_k):
    for c in range(n):
        alpha = 0.25 + 0.15 * ((r + c) % 3)
        rect = plt.Rectangle((kt_x + c * cell_w, q_y + (d_k - 1 - r) * cell_h),
                             cell_w, cell_h, facecolor=RED, alpha=alpha,
                             edgecolor="white", linewidth=1.2)
        ax.add_patch(rect)
# 列标签
for c in range(n):
    ax.text(kt_x + c * cell_w + cell_w / 2, q_y + d_k * cell_h + 0.15,
            tokens[c], ha="center", va="bottom", fontsize=10, color="#555555")

# --- = 号 ---
eq_x = kt_x + n * cell_w + 0.4
ax.text(eq_x, q_y + n * cell_h / 2, "=", fontsize=20, ha="center",
        va="center", color=INK)

# --- 结果矩阵 (n×n) ---
res_x = eq_x + 0.6
ax.text(res_x + n * cell_w / 2, q_y + n * cell_h + 0.4,
        "分数矩阵  ($n \\times n$)", ha="center", fontsize=12, color=GREEN)

# 示意分数值
scores = np.array([[2.0, 0.0, 1.0],
                   [0.0, 2.0, 1.0],
                   [1.0, 1.0, 0.0]])

for r in range(n):
    for c in range(n):
        val = scores[r, c]
        alpha = 0.15 + 0.3 * (val / 2.0)
        rect = plt.Rectangle((res_x + c * cell_w, q_y + (n - 1 - r) * cell_h),
                             cell_w, cell_h, facecolor=GREEN, alpha=alpha,
                             edgecolor="white", linewidth=1.2)
        ax.add_patch(rect)
        ax.text(res_x + c * cell_w + cell_w / 2,
                q_y + (n - 1 - r) * cell_h + cell_h / 2,
                f"{val:.0f}", ha="center", va="center", fontsize=11, color=INK)
    # 行标签
    ax.text(res_x - 0.15, q_y + (n - 1 - r) * cell_h + cell_h / 2,
            tokens[r], ha="right", va="center", fontsize=10, color="#555555")
# 列标签
for c in range(n):
    ax.text(res_x + c * cell_w + cell_w / 2, q_y + n * cell_h + 0.15,
            tokens[c], ha="center", va="bottom", fontsize=10, color="#555555")

# 注解
ax.text(res_x + n * cell_w / 2, q_y - 0.6,
        "第 $(i,j)$ 格 = $q_i \\cdot k_j$ = 位置 $i$ 对位置 $j$ 的相关度",
        ha="center", fontsize=10.5, color="#555555")

ax.set_xlim(-0.5, 12.5)
ax.set_ylim(1.5, 6.5)
ax.axis("off")
ax.set_aspect("equal")
save(fig, "../11-qk-matrix.png")
