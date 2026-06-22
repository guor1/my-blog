"""第 5 篇配图 1：Transformer 完整架构总图（合龙点大图）。

对应正文「整体架构」一节。左编码器栈、右解码器栈，含嵌入、位置编码、
各子层、交叉注意力连线、输出头。复刻《Attention is All You Need》Fig.1 的结构。
输出：assets/05-architecture.png
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
from _style import save

ATTN = "#ef6c00"      # 注意力子层
NORM = "#90a4ae"      # Add & Norm
FFN = "#1565c0"       # 前馈
EMB = "#2e7d32"       # 嵌入
HEAD = "#6a1b9a"      # 输出头
INK = "#222222"
GREY = "#888888"

ENC_CX = 3.0
DEC_CX = 8.4
W = 3.0
H = 0.72


def box(ax, cx, cy, label, fc, w=W, h=H, fs=10.5, tc="white"):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                 boxstyle="round,pad=0.02,rounding_size=0.08",
                 linewidth=0, facecolor=fc, zorder=3))
    ax.text(cx, cy, label, ha="center", va="center", color=tc, fontsize=fs, zorder=4)


def varrow(ax, cx, y0, y1, color=GREY, lw=1.8):
    ax.add_patch(FancyArrowPatch((cx, y0), (cx, y1), arrowstyle="-|>",
                 mutation_scale=13, linewidth=lw, color=color, zorder=2))


def oplus(ax, cx, cy, color=EMB):
    ax.add_patch(Circle((cx, cy), 0.22, facecolor="white", edgecolor=color,
                 linewidth=2.0, zorder=3))
    ax.text(cx, cy, "+", ha="center", va="center", fontsize=14, color=color, zorder=4)


fig, ax = plt.subplots(figsize=(11.5, 13.5))

# ============ 编码器栈 ============
# 底部输入
ax.text(ENC_CX, 0.1, "输入序列", ha="center", va="center", fontsize=11, color=INK)
varrow(ax, ENC_CX, 0.35, 0.75)
box(ax, ENC_CX, 1.1, "输入嵌入", EMB)
varrow(ax, ENC_CX, 1.46, 1.95)
oplus(ax, ENC_CX, 2.2)
ax.text(ENC_CX - 1.9, 2.2, "位置\n编码", ha="center", va="center", fontsize=9.5, color=EMB)
ax.add_patch(FancyArrowPatch((ENC_CX - 1.45, 2.2), (ENC_CX - 0.22, 2.2),
             arrowstyle="-|>", mutation_scale=11, linewidth=1.5, color=EMB, zorder=2))

# 编码器 block 外框
enc_lo, enc_hi = 2.7, 6.05
ax.add_patch(FancyBboxPatch((ENC_CX - 1.85, enc_lo), 3.7, enc_hi - enc_lo,
             boxstyle="round,pad=0.02,rounding_size=0.1",
             linewidth=1.3, edgecolor="#bbbbbb", facecolor="#f5f5f5", zorder=1))
ax.text(ENC_CX - 2.15, (enc_lo + enc_hi) / 2, "N×", ha="center", va="center",
        fontsize=14, color=INK, rotation=0)

varrow(ax, ENC_CX, 2.42, 2.78)
box(ax, ENC_CX, 3.1, "多头自注意力", ATTN)
varrow(ax, ENC_CX, 3.46, 3.74)
box(ax, ENC_CX, 4.0, "Add & Norm（残差+归一化）", NORM, fs=9.5)
varrow(ax, ENC_CX, 4.36, 4.74)
box(ax, ENC_CX, 5.0, "前馈网络 FFN", FFN)
varrow(ax, ENC_CX, 5.36, 5.64)
box(ax, ENC_CX, 5.7, "Add & Norm（残差+归一化）", NORM, fs=9.5)

# 编码器输出向上
varrow(ax, ENC_CX, 6.06, 6.6, color=ATTN, lw=2.0)
ax.text(ENC_CX, 6.75, "编码器输出", ha="center", va="center", fontsize=10, color=ATTN)

# ============ 解码器栈 ============
ax.text(DEC_CX, 0.1, "输出序列（右移一位）", ha="center", va="center", fontsize=11, color=INK)
varrow(ax, DEC_CX, 0.35, 0.75)
box(ax, DEC_CX, 1.1, "输出嵌入", EMB)
varrow(ax, DEC_CX, 1.46, 1.95)
oplus(ax, DEC_CX, 2.2)
ax.text(DEC_CX + 1.9, 2.2, "位置\n编码", ha="center", va="center", fontsize=9.5, color=EMB)
ax.add_patch(FancyArrowPatch((DEC_CX + 1.45, 2.2), (DEC_CX + 0.22, 2.2),
             arrowstyle="-|>", mutation_scale=11, linewidth=1.5, color=EMB, zorder=2))

# 解码器 block 外框
dec_lo, dec_hi = 2.7, 7.85
ax.add_patch(FancyBboxPatch((DEC_CX - 1.85, dec_lo), 3.7, dec_hi - dec_lo,
             boxstyle="round,pad=0.02,rounding_size=0.1",
             linewidth=1.3, edgecolor="#bbbbbb", facecolor="#f5f5f5", zorder=1))
ax.text(DEC_CX + 2.15, (dec_lo + dec_hi) / 2, "N×", ha="center", va="center",
        fontsize=14, color=INK)

varrow(ax, DEC_CX, 2.42, 2.78)
box(ax, DEC_CX, 3.1, "掩码多头自注意力", ATTN, fs=9.8)
varrow(ax, DEC_CX, 3.46, 3.74)
box(ax, DEC_CX, 4.0, "Add & Norm（残差+归一化）", NORM, fs=9.5)
varrow(ax, DEC_CX, 4.36, 4.74)
box(ax, DEC_CX, 5.0, "多头注意力（交叉）", ATTN, fs=9.8)
varrow(ax, DEC_CX, 5.36, 5.64)
box(ax, DEC_CX, 5.9, "Add & Norm（残差+归一化）", NORM, fs=9.5)
varrow(ax, DEC_CX, 6.26, 6.64)
box(ax, DEC_CX, 6.9, "前馈网络 FFN", FFN)
varrow(ax, DEC_CX, 7.26, 7.54)
box(ax, DEC_CX, 7.5, "Add & Norm（残差+归一化）", NORM, fs=9.5)

# ============ 交叉注意力连线（编码器输出 → 解码器交叉注意力）============
ax.add_patch(FancyArrowPatch((ENC_CX + 1.5, 6.6), (DEC_CX - 1.5, 5.0),
             arrowstyle="-|>", mutation_scale=15, linewidth=2.2, color=ATTN,
             linestyle="--", connectionstyle="arc3,rad=-0.15", zorder=2))
ax.text((ENC_CX + DEC_CX) / 2, 6.15, "编码器输出作为\n交叉注意力的 K, V",
        ha="center", va="center", fontsize=9.5, color=ATTN,
        bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor=ATTN, linewidth=1.0))

# ============ 输出头 ============
varrow(ax, DEC_CX, 7.86, 8.34)
box(ax, DEC_CX, 8.6, "线性层 Linear", HEAD)
varrow(ax, DEC_CX, 8.96, 9.24)
box(ax, DEC_CX, 9.5, "Softmax", HEAD)
varrow(ax, DEC_CX, 9.86, 10.3)
ax.text(DEC_CX, 10.5, "输出概率分布", ha="center", va="center", fontsize=11, color=HEAD)

# 标题
ax.text(5.7, 11.2, "Transformer 整体架构", ha="center", va="center",
        fontsize=16, color=INK)
# 两侧竖排标签（避免与高耸的解码器栈顶部文字相撞）
ax.text(-0.15, 4.3, "编码器  Encoder", ha="center", va="center",
        fontsize=12.5, color=INK, rotation=90)
ax.text(11.15, 5.0, "解码器  Decoder", ha="center", va="center",
        fontsize=12.5, color=INK, rotation=90)

ax.set_xlim(-0.5, 11.5)
ax.set_ylim(-0.2, 11.5)
ax.axis("off")
ax.set_aspect("equal")
save(fig, "../05-architecture.png")
