"""第 3 篇配图 1：Seq2Seq 的编码器-解码器结构（含自回归解码）。

对应正文「编码器-解码器范式」一节。
左：编码器按顺序读源句，把最后的隐藏状态压成上下文向量 c。
右：解码器从 c 出发，一个词一个词自回归地生成目标句。
输出：assets/03-seq2seq.png
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from _style import save

ENC = "#1565c0"
DEC = "#2e7d32"
CTX = "#ef6c00"
GREY = "#888888"
INK = "#222222"


def box(ax, x, y, w, h, label, fc, fs=12, tc="white"):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                 boxstyle="round,pad=0.02,rounding_size=0.1",
                 linewidth=0, facecolor=fc))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            color=tc, fontsize=fs)


def arrow(ax, p0, p1, color=GREY, lw=1.8, rad=0.0, ls="-"):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=14,
                 linewidth=lw, color=color, linestyle=ls,
                 connectionstyle=f"arc3,rad={rad}"))


fig, ax = plt.subplots(figsize=(13, 6))
bw, bh, y = 1.3, 1.1, 3.0

# ---------- 编码器 ----------
enc_x = [0.6, 2.3, 4.0]
src = ["我", "爱", "你"]
for i, x in enumerate(enc_x):
    box(ax, x, y, bw, bh, "编码器", ENC, fs=11)
    arrow(ax, (x + bw / 2, y - 0.9), (x + bw / 2, y))           # 输入
    ax.text(x + bw / 2, y - 1.1, src[i], ha="center", va="top", fontsize=14)
    if i < len(enc_x) - 1:
        arrow(ax, (x + bw, y + bh / 2), (enc_x[i + 1], y + bh / 2), color=ENC, lw=2.0)

# ---------- 上下文向量 c ----------
cx = 5.9
arrow(ax, (enc_x[-1] + bw, y + bh / 2), (cx, y + bh / 2), color=ENC, lw=2.0)
box(ax, cx, y, 1.5, bh, "上下文\n向量 $c$", CTX, fs=12)
ax.text(cx + 0.75, y + bh + 0.35, "整句被压成\n这一个固定向量", ha="center", va="bottom",
        fontsize=10.5, color=CTX)

# ---------- 解码器 ----------
dec_x = [8.2, 9.9, 11.6, 13.3]
dec_in = ["<bos>", "I", "love", "you"]
dec_out = ["I", "love", "you", "<eos>"]
arrow(ax, (cx + 1.5, y + bh / 2), (dec_x[0], y + bh / 2), color=CTX, lw=2.2)
for i, x in enumerate(dec_x):
    box(ax, x, y, bw, bh, "解码器", DEC, fs=11)
    # 输入（下）
    arrow(ax, (x + bw / 2, y - 0.9), (x + bw / 2, y))
    ax.text(x + bw / 2, y - 1.1, dec_in[i], ha="center", va="top", fontsize=12, color=INK)
    # 输出（上）
    arrow(ax, (x + bw / 2, y + bh), (x + bw / 2, y + bh + 0.9), color=DEC)
    ax.text(x + bw / 2, y + bh + 1.1, dec_out[i], ha="center", va="bottom",
            fontsize=13, color=DEC)
    # 解码器之间传隐藏状态
    if i < len(dec_x) - 1:
        arrow(ax, (x + bw, y + bh / 2), (dec_x[i + 1], y + bh / 2), color=DEC, lw=2.0)

# ---------- 自回归反馈（输出→下一步输入）----------
arrow(ax, (dec_x[0] + bw / 2, y + bh + 0.55),
      (dec_x[1] + bw / 2, y - 0.55), color="#b71c1c", lw=1.6, rad=-0.35, ls="--")
ax.text((dec_x[0] + dec_x[1]) / 2 + bw / 2, y + bh + 1.5,
        "上一步的输出 → 下一步的输入（自回归）", ha="center", va="bottom",
        fontsize=10.5, color="#b71c1c")

ax.set_xlim(-0.4, 15.2)
ax.set_ylim(0.3, 6.4)
ax.axis("off")
ax.set_aspect("equal")
save(fig, "../03-seq2seq.png")
