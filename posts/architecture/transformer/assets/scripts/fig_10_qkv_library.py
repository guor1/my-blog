"""第 10 篇配图 1：图书馆比喻——Query 找 Key 匹配，取 Value 融合。

左：Query（"你的问题"）与多个 Key（书脊标签）比对，得到相关度分数。
右：按分数加权混合 Value（书的内容），得到输出。
输出：assets/10-qkv-library.png
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from _style import save, INK, GREEN, GREEN_L

fig, ax = plt.subplots(figsize=(13, 7))

# --- 左侧：Query ---
q_x, q_y = 0.5, 4.0
rect = mpatches.FancyBboxPatch((q_x, q_y - 0.4), 2.2, 0.8,
                               boxstyle="round,pad=0.06",
                               facecolor="#e3f2fd", edgecolor="#1565c0", linewidth=2)
ax.add_patch(rect)
ax.text(q_x + 1.1, q_y, "Query", ha="center", va="center",
        fontsize=13, color="#1565c0", fontweight="bold")
ax.text(q_x + 1.1, q_y - 0.7, '"我想了解柔软的东西"', ha="center", va="center",
        fontsize=10, color="#555555")

# --- 中间：Key 列表（书脊标签）---
keys = ["小猫", "坐在", "垫子", "上"]
scores = [0.05, 0.02, 0.85, 0.08]  # 相关度
k_x = 4.5
k_start_y = 5.5

ax.text(k_x + 0.8, k_start_y + 0.6, "Key（书脊标签）", ha="center",
        fontsize=12, color="#c62828")

for i, (k, s) in enumerate(zip(keys, scores)):
    y = k_start_y - i * 1.2
    alpha = 0.3 + 0.6 * s
    rect = mpatches.FancyBboxPatch((k_x, y - 0.35), 1.6, 0.7,
                                   boxstyle="round,pad=0.04",
                                   facecolor="#ffcdd2", edgecolor="#c62828",
                                   linewidth=1.5, alpha=alpha)
    ax.add_patch(rect)
    ax.text(k_x + 0.8, y, k, ha="center", va="center", fontsize=11, color=INK)

    # 相关度箭头 + 分数
    arrow_start_x = q_x + 2.2 + 0.1
    arrow_end_x = k_x - 0.1
    ax.annotate("", xy=(arrow_end_x, y), xytext=(arrow_start_x, q_y),
                arrowprops=dict(arrowstyle="-|>", color="#888888",
                                linewidth=0.8 + 2.0 * s, alpha=0.4 + 0.6 * s))
    # 分数标注
    ax.text(k_x + 1.8, y, f"{s:.2f}", ha="left", va="center",
            fontsize=10, color="#c62828", alpha=0.5 + 0.5 * s)

# --- 右侧：Value + 加权求和 ---
v_x = 8.0
ax.text(v_x + 0.8, k_start_y + 0.6, "Value（书的内容）", ha="center",
        fontsize=12, color=GREEN)

values = ["活泼好动", "动作", "柔软平面物", "方位"]
for i, (v, s) in enumerate(zip(values, scores)):
    y = k_start_y - i * 1.2
    alpha = 0.3 + 0.6 * s
    rect = mpatches.FancyBboxPatch((v_x, y - 0.35), 1.8, 0.7,
                                   boxstyle="round,pad=0.04",
                                   facecolor="#c8e6c9", edgecolor=GREEN,
                                   linewidth=1.5, alpha=alpha)
    ax.add_patch(rect)
    ax.text(v_x + 0.9, y, v, ha="center", va="center", fontsize=10.5, color=INK)

# 加权求和箭头 → 输出
out_x, out_y = 8.3, 0.8
for i, s in enumerate(scores):
    y = k_start_y - i * 1.2
    ax.annotate("", xy=(out_x + 0.6, out_y + 0.5), xytext=(v_x + 0.9, y - 0.4),
                arrowprops=dict(arrowstyle="-|>", color=GREEN,
                                linewidth=0.6 + 2.0 * s, alpha=0.3 + 0.6 * s))

# 输出方块
rect = mpatches.FancyBboxPatch((out_x - 0.3, out_y - 0.4), 2.0, 0.8,
                               boxstyle="round,pad=0.06",
                               facecolor="#a5d6a7", edgecolor=GREEN, linewidth=2)
ax.add_patch(rect)
ax.text(out_x + 0.7, out_y, "输出", ha="center", va="center",
        fontsize=13, color=GREEN, fontweight="bold")
ax.text(out_x + 0.7, out_y - 0.7, '融合结果（主要含"垫子"的信息）',
        ha="center", va="center", fontsize=10, color="#555555")

# 流程标注
ax.text(3.3, 6.5, "Q · K → 分数 → softmax → 权重 → 加权求和 V → 输出",
        ha="left", va="center", fontsize=11, color="#333333",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#f5f5f5", edgecolor="#cccccc"))

ax.set_xlim(-0.2, 12.0)
ax.set_ylim(-0.5, 7.2)
ax.axis("off")
save(fig, "../10-qkv-library.png")
