"""第 3 篇配图 2：信息瓶颈——翻译质量随源句长度下降（示意）。

对应正文「信息瓶颈」一节。
固定长度的上下文向量装不下越来越长的句子，导致长句翻译质量明显下滑。
曲线为示意，刻画 Cho et al. (2014) 等观察到的趋势。
输出：assets/03-bottleneck.png
"""
import numpy as np
import matplotlib.pyplot as plt
from _style import save

length = np.linspace(0, 60, 200)

# 固定向量模型：短句尚可，超过容量后明显下滑（示意曲线）
fixed = 32 * np.exp(-((np.maximum(length - 8, 0) / 34) ** 2)) - 0.02 * length + 1
fixed = np.clip(fixed, 6, None)

# 理想参照：质量基本不随长度下降
ideal = 30 - 0.04 * length

fig, ax = plt.subplots(figsize=(9, 5.0))
ax.plot(length, ideal, color="#9e9e9e", linewidth=2.0, linestyle="--",
        label="理想：质量基本不随长度下降")
ax.plot(length, fixed, color="#c62828", linewidth=2.6,
        label="固定上下文向量：长句明显下滑")

ax.annotate("向量装不下了，\n信息开始大量丢失",
            xy=(45, np.interp(45, length, fixed)), xytext=(33, 26),
            fontsize=11, color="#c62828", ha="center",
            arrowprops=dict(arrowstyle="-|>", color="#c62828", linewidth=1.5))

ax.set_xlabel("源句长度（词数）", fontsize=12)
ax.set_ylabel("翻译质量（示意，越高越好）", fontsize=12)
ax.set_xlim(0, 60)
ax.set_ylim(0, 36)
ax.legend(fontsize=11, loc="lower left", frameon=False)
ax.grid(True, axis="y", color="#eeeeee", linewidth=0.8)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

save(fig, "../03-bottleneck.png")
