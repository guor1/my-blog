"""第 6 篇配图 1：向量点积的几何直觉——投影长度 = 相似度。

展示两对向量：一对方向相近（点积大）、一对近乎正交（点积≈0）。
输出：assets/06-dot-product.png
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from _style import save

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))

def draw_pair(ax, a, b, label_a, label_b, title, dp_text):
    origin = np.array([0, 0])
    ax.add_patch(FancyArrowPatch(origin, a, arrowstyle="-|>", mutation_scale=18,
                 linewidth=2.4, color="#1565c0"))
    ax.add_patch(FancyArrowPatch(origin, b, arrowstyle="-|>", mutation_scale=18,
                 linewidth=2.4, color="#c62828"))
    ax.text(a[0] + 0.08, a[1] + 0.12, label_a, fontsize=13, color="#1565c0")
    ax.text(b[0] + 0.08, b[1] + 0.12, label_b, fontsize=13, color="#c62828")
    # 投影虚线
    proj_len = np.dot(b, a) / np.linalg.norm(a)
    proj_vec = proj_len * a / np.linalg.norm(a)
    ax.plot([b[0], proj_vec[0]], [b[1], proj_vec[1]], '--', color="#999999", linewidth=1.2)
    ax.plot(*proj_vec, 'o', color="#999999", markersize=5)
    ax.set_title(title, fontsize=13, pad=10)
    ax.text(0.5, -0.45, dp_text, fontsize=12, ha="center", va="center",
            transform=ax.transAxes, color="#333333")
    ax.set_xlim(-0.3, 2.3)
    ax.set_ylim(-0.3, 2.3)
    ax.set_aspect("equal")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, color="#eeeeee", linewidth=0.8)

# 左：方向相近
a1 = np.array([2.0, 1.5])
b1 = np.array([1.8, 1.9])
draw_pair(ax1, a1, b1, "$\\mathbf{a}$", "$\\mathbf{b}$",
          "方向相近", "$\\mathbf{a}\\cdot\\mathbf{b}=6.45$（大，相似）")

# 右：近乎正交
a2 = np.array([2.0, 0.3])
b2 = np.array([0.2, 2.0])
draw_pair(ax2, a2, b2, "$\\mathbf{a}$", "$\\mathbf{b}$",
          "近乎正交", "$\\mathbf{a}\\cdot\\mathbf{b}=1.0$（小，不相似）")

fig.suptitle("点积 = 方向相似度 × 长度", fontsize=14, y=0.97)
save(fig, "../06-dot-product.png")
