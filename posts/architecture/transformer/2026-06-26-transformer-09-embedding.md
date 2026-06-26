# 词嵌入 Embedding

文本经过分词后变成一串整数 ID。但整数 ID 本身对模型来说毫无意义——ID 为 3724 的 token 不比 ID 为 501 的"大"或"近"。模型需要的是一种**连续的、有结构的**数字表示,让语义相近的 token 在数学空间里也彼此靠近。

**词嵌入（Embedding）** 就是把离散的 token ID 变成稠密向量的过程。它是 NLP 模型的第一层可学习参数——token 进来是一个整数,出去是一个几百维的向量,后续所有计算都在这个向量空间里进行。

这篇从 one-hot 的问题讲起,一步步推导出为什么需要嵌入、嵌入怎么工作、以及它在 Transformer 里扮演什么角色。

## 一、One-hot：最朴素的表示

拿到一个 token ID 后,最直接的表示方式是 **one-hot 编码**：假设词表大小为 $V$,每个 token 用一个 $V$ 维向量表示,其中只有对应位置是 1,其余全是 0。

例如词表大小 $V = 5$:

| Token | ID | One-hot 向量 |
|-------|---:|:------------|
| 猫 | 0 | $[1, 0, 0, 0, 0]$ |
| 狗 | 1 | $[0, 1, 0, 0, 0]$ |
| 鱼 | 2 | $[0, 0, 1, 0, 0]$ |
| 跑 | 3 | $[0, 0, 0, 1, 0]$ |
| 吃 | 4 | $[0, 0, 0, 0, 1]$ |

看起来很干净,但有三个致命问题:

### 1. 维度灾难

实际词表动辄几万。GPT-2 的词表是 50257——每个 token 就是一个 50257 维的向量,绝大多数位置是 0。用这种表示做矩阵运算,计算量和存储量都不可接受。

### 2. 语义正交

计算两个 one-hot 向量的点积（即向量的"相似度"）:

$$\text{one-hot}(\text{猫}) \cdot \text{one-hot}(\text{狗}) = 0$$

猫和狗的相似度是 0,猫和跑的相似度也是 0——**所有 token 两两正交,没有任何语义关系**。模型从 one-hot 表示里读不出"猫和狗都是动物"这样的信息。

### 3. 无法学习

One-hot 是固定的编码规则,不是可学习的参数。模型没有办法通过训练来调整这些向量,让它们更好地反映语义。

我们需要一种表示方式:维度低、能编码语义、可以学习。

## 二、嵌入的核心思想：查表

**Embedding 的本质极其简单——就是一次查表操作。**

准备一个矩阵 $\mathbf{E} \in \mathbb{R}^{V \times d}$，其中 $V$ 是词表大小,$d$ 是嵌入维度（一个超参数,通常 256–1024）。这个矩阵叫**嵌入矩阵（embedding matrix）**,它的第 $i$ 行就是第 $i$ 个 token 的向量表示。

给定一个 token ID $i$,嵌入操作就是:

$$\text{Embed}(i) = \mathbf{E}[i, :] \quad \text{(取第 } i \text{ 行)}$$

就这么简单——**用 ID 做行索引,取出对应的那一行**。

等价地,可以写成矩阵乘法: one-hot 向量 $\mathbf{x} \in \mathbb{R}^V$ 乘以嵌入矩阵:

$$\mathbf{x}^\top \mathbf{E} = \mathbf{E}[i, :]$$

因为 $\mathbf{x}$ 只有第 $i$ 位是 1,所以矩阵乘法的结果恰好就是 $\mathbf{E}$ 的第 $i$ 行。从这个角度看,**嵌入就是对 one-hot 做了一次线性变换,把 $V$ 维稀疏空间投影到 $d$ 维稠密空间**。

![嵌入就是查表：用 token ID 取出对应的行向量](assets/09-embedding-lookup.png)

### 维度对比

| | One-hot | Embedding |
|---|---|---|
| 维度 | $V$（几万） | $d$（几百） |
| 稀疏/稠密 | 极度稀疏（只有一个 1） | 稠密（每一位都有值） |
| 是否可学习 | 固定 | 可学习参数 |
| 语义信息 | 无 | 有（训练后习得） |

## 三、为什么嵌入能编码语义

嵌入矩阵 $\mathbf{E}$ 的每一行是随机初始化的——训练开始时,"猫"和"狗"的向量没有任何关系。但在训练过程中,**出现在相似上下文中的词,会被梯度推向相似的位置**。

这背后的直觉是分布式语义假说（distributional hypothesis）:

> **一个词的含义由它出现的上下文决定。**  
> ——J.R. Firth (1957): "You shall know a word by the company it keeps."

"猫" 和 "狗" 经常出现在相似的上下文里（"我养了一只___"、"___在沙发上睡觉"），所以训练时它们的梯度方向相似,最终在向量空间里彼此靠近。而"猫" 和 "民主"很少共享上下文,它们的向量就会远离。

训练完成后,嵌入空间会呈现出有意义的结构:

### 语义聚类

相似的词聚在一起——动物一簇、颜色一簇、动词一簇。

### 类比关系

经典例子:

$$\vec{\text{king}} - \vec{\text{man}} + \vec{\text{woman}} \approx \vec{\text{queen}}$$

"king 和 man 的差" ≈ "queen 和 woman 的差"——嵌入空间里的方向编码了"性别"这个语义维度。类似地:

$$\vec{\text{Paris}} - \vec{\text{France}} + \vec{\text{Japan}} \approx \vec{\text{Tokyo}}$$

"首都"关系也被编码为一个方向。

这些结构不是人工设计的,而是模型在大量文本上训练时**自动涌现**的。嵌入维度 $d$ 越高,能编码的语义维度就越多,表达力越强——但计算量也越大。

## 四、嵌入维度 $d$ 的选择

$d$ 是一个超参数。太小了,信息塞不下;太大了,参数多、过拟合、计算慢。

主流模型的选择:

| 模型 | 嵌入维度 $d$ | 词表大小 $V$ | 嵌入参数量 $V \times d$ |
|------|---:|---:|---:|
| Word2Vec | 300 | ~300K | 90M |
| BERT-base | 768 | 30,522 | 23M |
| BERT-large | 1024 | 30,522 | 31M |
| GPT-2 | 768 | 50,257 | 39M |
| GPT-3 (175B) | 12,288 | 50,257 | 617M |
| LLaMA 3 (70B) | 8,192 | 128,256 | 1,050M |

可以看到：嵌入矩阵的参数量 = $V \times d$,在小模型里占总参数的很大比例（BERT-base 总参数 110M,嵌入就占了 23M ≈ 21%）,但在大模型里占比越来越小（GPT-3 总参数 175B,嵌入只占 0.35%）。

Transformer 原论文用的 $d_{\text{model}} = 512$,这也是 Transformer 内部所有层的统一宽度——嵌入维度 = 模型维度,保证嵌入输出可以直接送入后续的注意力层,不需要额外的维度转换。

## 五、从 Word2Vec 到上下文嵌入

### 静态嵌入的时代

在 Transformer 之前,词嵌入有一段辉煌的独立发展期:

- **Word2Vec**（Mikolov et al., 2013）——用浅层神经网络在大语料上训练,得到每个词的固定向量。两种架构: CBOW（用上下文预测中心词）和 Skip-gram（用中心词预测上下文）。
- **GloVe**（Pennington et al., 2014）——利用全局共现矩阵的统计信息,兼顾局部窗口和全局统计。
- **FastText**（Bojanowski et al., 2017）——在 Word2Vec 基础上加入字符 n-gram,让模型能为从未见过的词生成合理向量。

这些方法训练出的嵌入是**静态的**——每个词有且只有一个向量,无论出现在什么上下文里。"bank" 在"river bank"和"bank account"里是同一个向量,语义歧义无法区分。

### 上下文嵌入

Transformer（以及之前的 ELMo）带来了**上下文嵌入（contextual embedding）**:

1. 先用嵌入矩阵查表,得到**静态嵌入**（这一步和 Word2Vec 一样）。
2. 再让这些向量经过多层注意力,每一层都让每个 token 的表示**融合上下文信息**。
3. 最终输出的向量不再是固定的——同一个 token 在不同句子里有不同的表示。

所以在 Transformer 里,嵌入矩阵只是**起点**——它提供了每个 token 的初始表示,后续的注意力层负责把上下文信息注入进去。最终每个位置输出的向量,既包含了 token 本身的语义,也包含了它在当前句子中的角色。

![静态嵌入 vs 上下文嵌入](assets/09-static-vs-contextual.png)

## 六、Embedding 在 Transformer 里的具体位置

在 Transformer 的前向传播中,embedding 出现在**最前面**:

1. **Tokenize**：文本 → token ID 序列,如 $[1042, 7, 553, 12]$
2. **Embedding lookup**：每个 ID 查表得到 $d$ 维向量 → 形状从 $(n,)$ 变成 $(n, d)$
3. **加上位置编码**（注意力本身不感知顺序，需要额外注入位置信息）
4. 送入 Encoder/Decoder 的注意力层

代码层面,PyTorch 里就一行:

```python
import torch.nn as nn

# 定义嵌入层：词表 50257,维度 768
embedding = nn.Embedding(num_embeddings=50257, embedding_dim=768)

# 输入：一个 batch 的 token ID,形状 (batch_size, seq_len)
token_ids = torch.tensor([[1042, 7, 553, 12]])  # (1, 4)

# 输出：(batch_size, seq_len, d) = (1, 4, 768)
vectors = embedding(token_ids)
```

`nn.Embedding` 内部就是一个 $(V, d)$ 的参数矩阵,`forward` 就是按 ID 取行——没有激活函数、没有偏置,纯粹的查表。

### 缩放因子

Transformer 原论文有一个细节：embedding 输出会乘以 $\sqrt{d_{\text{model}}}$:

$$\text{output} = \mathbf{E}[\text{token\_ids}] \times \sqrt{d_{\text{model}}}$$

原因：嵌入向量的初始化通常让每个分量均值为 0、方差为 1,这样整个向量的范数（长度）大约是 $\sqrt{d}$。而后面要加的位置编码,其范数也大约是 $\sqrt{d}$（正弦函数值在 $[-1, 1]$）。如果不缩放,当 $d$ 很大时,嵌入向量的"声音"会被位置编码淹没。乘以 $\sqrt{d}$ 把嵌入的范数拉到 $d$ 量级,让两者的贡献更平衡。

## 七、权重共享（Weight Tying）

很多模型（包括 Transformer 原论文）会在**输入嵌入**和**输出层**之间共享权重:

- 输入嵌入：token ID → $d$ 维向量（$\mathbf{E} \in \mathbb{R}^{V \times d}$）
- 输出层：$d$ 维隐藏状态 → $V$ 维 logits（线性层 $\mathbf{W} \in \mathbb{R}^{d \times V}$）

如果让 $\mathbf{W} = \mathbf{E}^\top$,就是**权重共享**。

好处:
1. **省参数**——嵌入矩阵和输出矩阵是同一组参数,参数量直接减半（对小模型来说节省可观）。
2. **语义一致**——输入和输出用同一个向量空间：输入时"猫"映射到某个方向,输出时模型也往同一个方向投影来预测"猫"——两端的语义对齐,训练更容易收敛。
3. **正则化效果**——减少了自由参数,相当于隐式正则化。

直觉上：输出层做的事情是"在词表中找到和当前隐藏状态最像的 token",这就是一次相似度搜索——和嵌入层做的事情（"把 token 映射到语义空间"）天然对偶。共享权重只是把这个对偶关系显式化了。

## 八、总结

| 概念 | 一句话 |
|------|--------|
| One-hot | $V$ 维稀疏向量,维度灾难、无语义、不可学习 |
| Embedding | 用 token ID 查表取 $d$ 维稠密向量——本质是可学习的线性投影 |
| 嵌入矩阵 | $\mathbf{E} \in \mathbb{R}^{V \times d}$,第 $i$ 行是 token $i$ 的向量表示 |
| 语义结构 | 相似上下文中的词被推到向量空间的相近位置（分布式假说） |
| 静态 vs 上下文 | 嵌入矩阵给静态起点,注意力层注入上下文 → 同词不同义 |
| $\sqrt{d}$ 缩放 | 平衡嵌入与位置编码的范数量级 |
| 权重共享 | 输入嵌入 = 输出层转置,省参数、语义对齐 |

一句话收尾：**Embedding 是模型与语言的接口——它把人类的符号（token）翻译成模型能计算的向量,并在训练中自动学会用空间距离表达语义关系。**

## 参考

- Mikolov et al., "Efficient Estimation of Word Representations in Vector Space" (2013) — Word2Vec
- Pennington, Socher & Manning, "GloVe: Global Vectors for Word Representation" (2014)
- Bojanowski et al., "Enriching Word Vectors with Subword Information" (2017) — FastText
- Vaswani et al., "Attention Is All You Need" (2017), Section 3.4 — Embedding 与权重共享
- Press & Wolf, "Using the Output Embedding to Improve Language Models" (2017) — Weight Tying
