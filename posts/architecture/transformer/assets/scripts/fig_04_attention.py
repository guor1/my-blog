"""第 4 篇配图 1：注意力机制——解码器每步对所有编码器状态动态加权求和。

对应正文「核心思想」一节。
权重 α 决定「这一步该看源句的哪里」，箭头粗细/深浅表示权重大小。
输出：assets/04-attention.png
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
from _style import save

ENC = "#1565c0"
DEC = "#2e7d32"
CTX = "#ef6c00"
INK = "#222222"
GREY = "#999999"


def box(ax, x, y, w, h, label, fc, fs=12, tc="white"):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                 boxstyle="round,pad=0.02,rounding_size=0.1",
                 linewidth=0, facecolor=fc))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            color=tc, fontsize=fs)


fig, ax = plt.subplots(figsize=(12, 6.2))

# ---------- 编码器状态（底部） ----------
enc_x = [0.6, 2.4, 4.2, 6.0]
bw, bh, ey = 1.3, 0.9, 0.9
src = ["我", "真的", "爱", "你"]
weights = [0.08, 0.14, 0.66, 0.12]   # 高亮 h3（爱）
hlabels = ["$h_1$", "$h_2$", "$h_3$", "$h_4$"]
for i, x in enumerate(enc_x):
    box(ax, x, ey, bw, bh, hlabels[i], ENC, fs=13)
    ax.text(x + bw / 2, ey - 0.35, src[i], ha="center", va="top", fontsize=13)

# ---------- 求和节点 Σ ----------
sx, sy = 3.35, 4.5
ax.add_patch(Circle((sx, sy), 0.5, facecolor="white", edgecolor=CTX, linewidth=2.6))
ax.text(sx, sy, "Σ", ha="center", va="center", fontsize=20, color=CTX)

# ---------- 加权箭头 ----------
for i, x in enumerate(enc_x):
    a = weights[i]
    p0 = (x + bw / 2, ey + bh)
    p1 = (sx, sy - 0.5)
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=12,
                 linewidth=1 + a * 11, color=CTX, alpha=0.25 + a,
                 connectionstyle="arc3,rad=0.05"))
    # 权重标签
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    ax.text(mx - 0.25, my, f"$\\alpha_{i+1}{{=}}{a:.2f}$", ha="right", va="center",
            fontsize=10.5, color=INK)

# ---------- 上下文 c_t → 解码器 ----------
dx, dy, dw, dh = 8.6, 4.0, 1.7, 1.2
ax.add_patch(FancyArrowPatch((sx + 0.5, sy), (dx, dy + dh / 2),
             arrowstyle="-|>", mutation_scale=15, linewidth=2.4, color=CTX))
ax.text((sx + 0.5 + dx) / 2, sy + 0.55, "$c_t=\\sum_j \\alpha_{tj}\\,h_j$",
        ha="center", va="bottom", fontsize=13, color=CTX)
box(ax, dx, dy, dw, dh, "解码器\n第 $t$ 步", DEC, fs=12)

# 输出
ax.add_patch(FancyArrowPatch((dx + dw / 2, dy + dh), (dx + dw / 2, dy + dh + 0.9),
             arrowstyle="-|>", mutation_scale=15, linewidth=2.0, color=DEC))
ax.text(dx + dw / 2, dy + dh + 1.1, "输出 $y_t$", ha="center", va="bottom",
        fontsize=13, color=DEC)

# 打分说明（解码器状态 → 给每个 h 打分）
ax.add_patch(FancyArrowPatch((dx, dy + dh / 2), (sx + 0.5, sy - 0.7),
             arrowstyle="-|>", mutation_scale=12, linewidth=1.4, color=GREY,
             linestyle="--", connectionstyle="arc3,rad=0.3"))
ax.text(6.5, 2.7, "用解码器状态 $s_{t-1}$\n给每个 $h_j$ 打分得到 $\\alpha$",
        ha="center", va="center", fontsize=10.5, color=GREY)

ax.text(3.2, 6.0, "每一步动态决定：该看源句的哪些位置", ha="center", va="center",
        fontsize=12.5, color=INK)

ax.set_xlim(-0.3, 11.0)
ax.set_ylim(0.0, 6.4)
ax.axis("off")
ax.set_aspect("equal")
save(fig, "../04-attention.png")
