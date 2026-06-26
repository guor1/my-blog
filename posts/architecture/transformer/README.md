# 系列 · 30 篇讲透 Transformer 架构

> 用 30 篇文章,从「为什么需要它」一路讲到「从零实现」。
> 设计思路:**先建立动机,再打磨直觉,最后才上完整架构和现代变体**——
> 让读者每读一篇都觉得「上一篇的疑问被解决了」,而不是一上来堆公式。

## 写作规则

> 这几条是硬约束,每篇都要遵守。

1. **每篇独立成文**。不预设读者读过前面任何一篇;每篇都要能单独读懂、单独有价值。
2. **引用只能向前**。后面的文章可以引用前面的;前面的文章**不引用后面的**——不做「下一篇预告」式的前向链接,不在正文里说「后面那篇会讲」。
3. **不点破系列意图**。正文里不告诉读者「这篇是为讲 Transformer 做铺垫」。每篇都当作一篇就事论事的独立技术文来写,而不是一个大连载的零件。
4. **不限篇幅,但必须讲透**。不为了控制长度而省略;每个概念都写到足够细致——宁可长,不要一知半解。该展开的推导、该举的例子、该补的直觉,一个都不少。
5. **不写 YAML frontmatter**。mdnice 不渲染 `---` 元信息块,正文**直接以 `# 标题` 开头**。日期靠文件名(`YYYY-MM-DD-...`)、分类靠目录(`architecture/`)记录,与仓库现有文章一致。

> 注:本 README 是系列索引,负责把所有文章串起来;上面的规则只约束**文章正文**,不约束这份索引。

## 配图规范

> 渲染目标:**mdnice → 微信公众号**。这决定了两条硬限制:
> - **不能用 Mermaid**(mdnice 不支持),所有图必须是**图片文件**。
> - **图片用 PNG**(公众号对 SVG 支持差),不用 SVG。
> - **公式可以用** LaTeX(mdnice 原生支持),行内 `$...$`,独立 `$$...$$`。

按内容类型选工具:

| 内容 | 工具 | 产物 |
|------|------|------|
| 结构 / 流程 / 数据流图 | **matplotlib 脚本**(框线箭头) | PNG |
| 真实数据图(注意力热力图、正弦曲线、复杂度增长等) | **matplotlib 脚本** | PNG |
| 数学公式 | **LaTeX**(mdnice 内置) | `$...$` / `$$...$$` |

**图片生产流程**(已落地,见 `assets/`):

- 所有绘图脚本放 `assets/scripts/`,共享样式模块 [`_style.py`](assets/scripts/_style.py)(统一 SimHei 中文字体、白底、PNG 导出)。
- 每篇的图脚本命名 `fig_NN_*.py`,在 `scripts/` 目录下运行,输出 PNG 到 `assets/NN-*.png`。
- 正文用相对路径引用:`![说明](assets/NN-name.png)`。
- 脚本一并提交,保证图**可复现、可改**;改图改脚本重跑,不手 P。

**原则**:

- 图片优先 **PNG**(公众号兼容);中文统一 SimHei,避免缺字方块。
- 每张图都要有**说明文字**,不靠图自己说话——正文要能在没看图时也读得懂。

## 阅读路线图

难度曲线:模块一、二是缓坡热身 → **模块三(10–14)是全系列难度峰值,放慢多配图** → 模块四五合龙架构 → 模块六七拓展到现代与实践。

三个「合龙点」适合配大图复盘:**第 5 篇**(全局蓝图)、**第 19 篇**(Encoder Block)、**第 24 篇**(整张架构图)。

---

## 模块一 · 为什么需要 Transformer（动机,5 篇）

不讲清楚「前人卡在哪」,读者就理解不了 Transformer 每个设计为什么存在。

| # | 标题 | slug | 读完能回答 |
|---|------|------|-----------|
| 1 | 序列建模到底难在哪 | `transformer-01-sequence-modeling` | 什么是「上下文依赖」,为什么序列建模难 |
| 2 | RNN / LSTM / GRU 回顾与瓶颈 | `transformer-02-rnn-bottleneck` | RNN 为什么处理不好长依赖、为什么无法并行 |
| 3 | Seq2Seq 与 Encoder-Decoder 范式 | `transformer-03-seq2seq` | 「信息瓶颈」问题是什么 |
| 4 | 注意力机制的诞生 | `transformer-04-birth-of-attention` | Bahdanau/Luong attention 解决了什么 |
| 5 | 《Attention is All You Need》导读 | `transformer-05-paper-overview` | 整张架构图各部分分别负责什么(全局蓝图) |

## 模块二 · 数学与基础预备（4 篇）

只补「读懂注意力必需」的最小数学,不做线代教程。

| # | 标题 | slug | 读完能回答 |
|---|------|------|-----------|
| 6 | 向量、矩阵与点积 | `transformer-06-dot-product` | 为什么点积可以表示相似度 |
| 7 | Softmax 与概率分布 | `transformer-07-softmax` | 注意力权重是怎么算出来的 |
| 8 | 分词 Tokenization | `transformer-08-tokenization` | 文本如何变成 token(BPE/WordPiece) |
| 9 | 词嵌入 Embedding | `transformer-09-embedding` | 从 one-hot 到稠密向量空间的意义 |

## 模块三 · 自注意力核心（5 篇,全系列重心）

| # | 标题 | slug | 读完能回答 |
|---|------|------|-----------|
| 10 | 自注意力直觉:Q/K/V | `transformer-10-self-attention-intuition` | Query/Key/Value 各自是什么 |
| 11 | Scaled Dot-Product Attention 推导 | `transformer-11-scaled-dot-product` | 注意力公式每一步在做什么 |
| 12 | 为什么要除以 √dₖ | `transformer-12-why-scale` | 缩放的真正原因(梯度/方差视角) |
| 13 | 多头注意力 Multi-Head | `transformer-13-multi-head` | 为什么一个头不够 |
| 14 | 矩阵化实现与 O(n²) 复杂度 | `transformer-14-complexity` | 注意力为什么是平方复杂度(为后文埋伏笔) |

## 模块四 · 让它真正能工作的配件（5 篇）

| # | 标题 | slug | 读完能回答 |
|---|------|------|-----------|
| 15 | 位置编码 | `transformer-15-positional-encoding` | 注意力本身没有位置概念,如何补上 |
| 16 | 残差连接 | `transformer-16-residual` | 残差如何充当「梯度高速公路」 |
| 17 | 层归一化 LayerNorm | `transformer-17-layernorm` | Pre-LN vs Post-LN 的取舍 |
| 18 | 前馈网络 FFN | `transformer-18-ffn` | 每个位置上的非线性变换在做什么 |
| 19 | 拼出一个完整 Encoder Block | `transformer-19-encoder-block` | 14–18 如何组装成一个 Block(合龙点) |

## 模块五 · 完整架构（5 篇）

| # | 标题 | slug | 读完能回答 |
|---|------|------|-----------|
| 20 | Encoder 堆叠 | `transformer-20-encoder-stack` | 信息如何逐层抽象 |
| 21 | Decoder 与 Masked Self-Attention | `transformer-21-decoder-masking` | 因果掩码如何防止「偷看未来」 |
| 22 | Cross-Attention | `transformer-22-cross-attention` | Decoder 如何「看」Encoder |
| 23 | 输出层 | `transformer-23-output-layer` | 线性投影 + Softmax 与权重共享 |
| 24 | 端到端走一遍 | `transformer-24-end-to-end` | 一次完整翻译的前向过程(合龙点) |

## 模块六 · 训练 Transformer（3 篇）

| # | 标题 | slug | 读完能回答 |
|---|------|------|-----------|
| 25 | 损失、Teacher Forcing、warmup + Adam | `transformer-25-training` | 原论文的训练配方 |
| 26 | 推理与生成 | `transformer-26-inference` | 自回归生成、贪心/Beam Search/采样的区别 |
| 27 | 正则化 | `transformer-27-regularization` | Dropout 与 Label Smoothing 的作用 |

## 模块七 · 从原始 Transformer 到现代（3 篇）

| # | 标题 | slug | 读完能回答 |
|---|------|------|-----------|
| 28 | 三大范式:BERT / GPT / T5 | `transformer-28-paradigms` | Encoder-only / Decoder-only / Enc-Dec 的取舍 |
| 29 | 效率与现代改进概览 | `transformer-29-modern-improvements` | FlashAttention、KV Cache、RoPE、GQA、MoE 各解决什么 |
| 30 | 动手:PyTorch 从零实现最小 Transformer | `transformer-30-implementation` | 如何把前 29 篇变成可运行代码 |

> 第 30 篇的代码从第 19 篇起就逐篇铺垫(每篇末尾贴对应片段),最后自然拼成完整实现,而不是最后一篇硬塞。

---

## 篇幅不够时的扩展方向（按价值排序）

如果要加深,优先补这几篇,可无缝接在第 30 篇后或插进相关模块:

- **可视化与可解释性** —— attention 热力图、探针,让抽象概念可见(建议插在模块三后)
- **微调实战** —— 指令微调 / LoRA / PEFT
- **对齐** —— RLHF / DPO 简介
- **ViT 与多模态** —— 把同一套架构搬到图像
- **Scaling Laws 与涌现能力**
- **长上下文技术** —— 滑动窗口、稀疏注意力、外推
- **部署优化** —— 量化、蒸馏、vLLM/推理引擎

---

## 进度追踪

文件命名遵循仓库规则:`YYYY-MM-DD-<slug>.md`,放在本目录下。

- [x] 01–05 模块一 · 动机　（✅ 01 序列建模难在哪 / ✅ 02 RNN 瓶颈 / ✅ 03 Seq2Seq / ✅ 04 注意力诞生 / ✅ 05 论文导读·全局蓝图）
- [x] 06–09 模块二 · 预备　（✅ 06 向量矩阵点积 / ✅ 07 Softmax / ✅ 08 分词 Tokenization / ✅ 09 词嵌入 Embedding）
- [ ] 10–14 模块三 · 自注意力核心　（✅ 10 自注意力直觉 Q/K/V / ✅ 11 Scaled Dot-Product 推导）
- [ ] 15–19 模块四 · 配件
- [ ] 20–24 模块五 · 完整架构
- [ ] 25–27 模块六 · 训练
- [ ] 28–30 模块七 · 现代与实践
