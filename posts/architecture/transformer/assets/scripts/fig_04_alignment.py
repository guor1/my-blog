"""第 4 篇配图 2：注意力对齐热力图——法英翻译中的语序重排。

对应正文「可解释性：对齐矩阵」一节。
横轴是源语言（法语），纵轴是目标语言（英语），格子颜色深浅表示 α 权重大小。
展示注意力如何自动学会语序调换。
输出：assets/04-alignment.png
"""
import numpy as np
import matplotlib.pyplot as plt
from _style import save

# 法语 → 英语（仿 Bahdanau 2015 论文典型例子）
src = ["L'", "accord", "sur", "la", "zone", "économique", "européenne"]
tgt = ["The", "agreement", "on", "the", "European", "Economic", "Area"]

# 手工设计的对齐矩阵（语序重排：法语 zone économique européenne ↔ 英语 European Economic Area）
# shape: (tgt_len=7, src_len=7)
align = np.array([
    [0.82, 0.10, 0.02, 0.02, 0.01, 0.02, 0.01],  # The ← L'
    [0.05, 0.80, 0.05, 0.03, 0.03, 0.02, 0.02],  # agreement ← accord
    [0.02, 0.05, 0.80, 0.05, 0.03, 0.03, 0.02],  # on ← sur
    [0.02, 0.03, 0.05, 0.75, 0.05, 0.05, 0.05],  # the ← la
    [0.01, 0.02, 0.02, 0.02, 0.08, 0.10, 0.75],  # European ← européenne
    [0.01, 0.02, 0.02, 0.02, 0.10, 0.73, 0.10],  # Economic ← économique
    [0.01, 0.02, 0.02, 0.02, 0.75, 0.10, 0.08],  # Area ← zone
], dtype=float)

fig, ax = plt.subplots(figsize=(7.5, 6.5))
im = ax.imshow(align, cmap="YlOrRd", vmin=0, vmax=1, aspect="auto")

ax.set_xticks(range(len(src)))
ax.set_xticklabels(src, fontsize=12, rotation=30, ha="right")
ax.set_yticks(range(len(tgt)))
ax.set_yticklabels(tgt, fontsize=12)
ax.set_xlabel("源语言（法语）", fontsize=12, labelpad=10)
ax.set_ylabel("目标语言（英语）", fontsize=12, labelpad=10)

# 标注语序重排区域
ax.plot([3.6, 6.4, 6.4, 3.6, 3.6], [3.6, 3.6, 6.4, 6.4, 3.6],
        color="#1565c0", linewidth=2.0, linestyle="--")
ax.text(6.8, 5.0, "语序重排:\nzone économique européenne\n→ European Economic Area",
        fontsize=9.5, color="#1565c0", va="center", ha="left",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor="#1565c0", linewidth=1.2))

fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label="注意力权重 $\\alpha$")
fig.tight_layout()
save(fig, "../04-alignment.png")
