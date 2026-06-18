"""第 1 篇配图：信息沿「传话链」逐站衰减。

对应正文「长距离依赖容易断线」一节。
输出：assets/01-chain-decay.png
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from _style import save, GREEN, GREEN_L, GREY, RED_L, RED

# 五个节点：词1 → 词2 → … → 词99 → 词100
nodes = [
    ("词 1\n信息满格", GREEN, "white"),
    ("词 2", GREEN_L, "white"),
    ("…", GREY, "black"),
    ("词 99", RED_L, "black"),
    ("词 100\n所剩无几", RED, "white"),
]

fig, ax = plt.subplots(figsize=(10, 2.4))
box_w, box_h, gap = 1.7, 1.1, 0.9
y = 0

for i, (label, fc, tc) in enumerate(nodes):
    x = i * (box_w + gap)
    box = FancyBboxPatch((x, y), box_w, box_h,
                         boxstyle="round,pad=0.02,rounding_size=0.12",
                         linewidth=0, facecolor=fc)
    ax.add_patch(box)
    ax.text(x + box_w / 2, y + box_h / 2, label,
            ha="center", va="center", color=tc, fontsize=13, fontweight="bold")
    if i > 0:
        x_prev = (i - 1) * (box_w + gap) + box_w
        arrow = FancyArrowPatch((x_prev, y + box_h / 2), (x, y + box_h / 2),
                                arrowstyle="-|>", mutation_scale=18,
                                linewidth=1.8, color="#555555")
        ax.add_patch(arrow)

ax.text((len(nodes) - 1) * (box_w + gap) / 2 + box_w / 2, -0.7,
        "信息只能沿链一站一站后传，越往后，词 1 的影响越淡",
        ha="center", va="center", fontsize=11, color="#666666")

total_w = (len(nodes) - 1) * (box_w + gap) + box_w
ax.set_xlim(-0.4, total_w + 0.4)
ax.set_ylim(-1.2, box_h + 0.3)
ax.axis("off")
ax.set_aspect("equal")

save(fig, "../01-chain-decay.png")
