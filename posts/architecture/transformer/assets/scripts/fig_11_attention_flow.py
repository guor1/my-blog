"""第 11 篇配图 2：Scaled Dot-Product Attention 计算流程图。

从 Q/K/V 出发，经过 MatMul → Scale → Softmax → MatMul 得到输出。
采用 Transformer 原论文的流程框图风格。
输出：assets/11-attention-flow.png
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from _style import save, INK

fig, ax = plt.subplots(figsize=(8, 10))

BLUE = "#1565c0"
RED = "#c62828"
GREEN = "#2e7d32"
GREY = "#616161"
BG = "#f5f5f5"

# 布局：从下到上
# 层级 y 坐标
levels = {
    "inputs": 0.5,
    "matmul1": 2.2,
    "scale": 3.8,
    "softmax": 5.4,
    "matmul2": 7.0,
    "output": 8.6,
}

box_w, box_h = 2.4, 0.9
cx = 4.0  # 中心 x

def draw_box(ax, x, y, w, h, label, color, fill=BG):
    rect = mpatches.FancyBboxPatch((x - w/2, y - h/2), w, h,
                                   boxstyle="round,pad=0.08",
                                   facecolor=fill, edgecolor=color, linewidth=2)
    ax.add_patch(rect)
    ax.text(x, y, label, ha="center", va="center", fontsize=12, color=color)

def arrow(ax, x1, y1, x2, y2, color=GREY):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, linewidth=1.5))

# --- 输入层 ---
# Q, K, V 三个入口
q_x, k_x, v_x = 1.8, 4.0, 6.2
inp_y = levels["inputs"]

draw_box(ax, q_x, inp_y, 1.4, 0.7, "$Q$", BLUE, "#e3f2fd")
draw_box(ax, k_x, inp_y, 1.4, 0.7, "$K$", RED, "#ffebee")
draw_box(ax, v_x, inp_y, 1.4, 0.7, "$V$", GREEN, "#e8f5e9")

# --- MatMul 1: Q × K^T ---
m1_y = levels["matmul1"]
draw_box(ax, cx - 1.1, m1_y, box_w, box_h, "MatMul ($QK^\\top$)", GREY)
# 右侧标注维度
ax.text(cx - 1.1 + box_w/2 + 0.3, m1_y, "$n \\times n$", fontsize=9.5,
        ha="left", va="center", color="#888888")

# 箭头：Q → MatMul1, K → MatMul1
arrow(ax, q_x, inp_y + 0.35, cx - 1.7, m1_y - 0.45)
arrow(ax, k_x, inp_y + 0.35, cx - 1.1, m1_y - 0.45)

# --- Scale ---
sc_y = levels["scale"]
draw_box(ax, cx - 1.1, sc_y, box_w, box_h, "Scale ($\\div \\sqrt{d_k}$)", GREY)

arrow(ax, cx - 1.1, m1_y + 0.45, cx - 1.1, sc_y - 0.45)

# --- Softmax ---
sm_y = levels["softmax"]
draw_box(ax, cx - 1.1, sm_y, box_w, box_h, "Softmax（按行）", GREY)

arrow(ax, cx - 1.1, sc_y + 0.45, cx - 1.1, sm_y - 0.45)

# 右侧标注
ax.text(cx - 1.1 + box_w/2 + 0.3, sm_y, "权重矩阵", fontsize=9.5,
        ha="left", va="center", color="#888888")

# --- MatMul 2: weights × V ---
m2_y = levels["matmul2"]
draw_box(ax, cx, m2_y, box_w, box_h, "MatMul（权重 $\\times V$）", GREY)

arrow(ax, cx - 1.1, sm_y + 0.45, cx, m2_y - 0.45)
# V 的箭头：直接从底部上来到 MatMul2
arrow(ax, v_x, inp_y + 0.35, v_x, m2_y - 0.8)
arrow(ax, v_x, m2_y - 0.8, cx + box_w/2 - 0.3, m2_y - 0.45)

# --- Output ---
out_y = levels["output"]
draw_box(ax, cx, out_y, 2.0, 0.7, "Output", GREEN, "#c8e6c9")
ax.text(cx + 1.2, out_y, "$n \\times d_v$", fontsize=9.5,
        ha="left", va="center", color="#888888")

arrow(ax, cx, m2_y + 0.45, cx, out_y - 0.35)

# 标题
ax.text(cx, 9.8, "Scaled Dot-Product Attention", ha="center",
        fontsize=14, color=INK)

ax.set_xlim(0, 8.0)
ax.set_ylim(-0.3, 10.3)
ax.axis("off")
save(fig, "../11-attention-flow.png")
