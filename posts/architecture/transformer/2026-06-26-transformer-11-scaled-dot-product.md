# Scaled Dot-Product Attention 推导

自注意力的核心思想是：用 Query 和 Key 的点积衡量相关度,再用 softmax 把分数变成权重,最后用权重对 Value 加权求和。这一篇正式把这个过程翻译成数学——逐步推导 Transformer 的核心公式：

$$\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right) V$$

这个公式只有一行，但信息密度极高。我们一步一步拆开，每一步都对应一个清晰的直觉，保证你看到任何一个符号都能说出"它在做什么、为什么"。

## 一、从单个 token 的视角出发

先忘掉矩阵，只看**一个 token**（位置 $i$）怎么计算它的注意力输出。

### Step 1：投影

位置 $i$ 的输入向量 $\mathbf{x}_i \in \mathbb{R}^d$ 通过三个投影矩阵：

$$\mathbf{q}_i = \mathbf{x}_i \mathbf{W}^Q, \quad \mathbf{k}_i = \mathbf{x}_i \mathbf{W}^K, \quad \mathbf{v}_i = \mathbf{x}_i \mathbf{W}^V$$

其中 $\mathbf{W}^Q, \mathbf{W}^K \in \mathbb{R}^{d \times d_k}$，$\mathbf{W}^V \in \mathbb{R}^{d \times d_v}$。

- $\mathbf{q}_i \in \mathbb{R}^{d_k}$：位置 $i$ 的查询向量——"我在找什么"。
- $\mathbf{k}_j \in \mathbb{R}^{d_k}$：位置 $j$ 的键向量——"我能被什么找到"。
- $\mathbf{v}_j \in \mathbb{R}^{d_v}$：位置 $j$ 的值向量——"找到后拿走什么"。

注意 Q 和 K 的维度必须相同（都是 $d_k$），因为它们要做点积。V 的维度 $d_v$ 可以不同（但原论文中 $d_k = d_v = 64$）。

### Step 2：打分

位置 $i$ 对位置 $j$ 的相关度分数：

$$e_{ij} = \mathbf{q}_i \cdot \mathbf{k}_j = \sum_{l=1}^{d_k} q_{il} \cdot k_{jl}$$

这就是点积——方向越一致，分数越高。

位置 $i$ 需要对**所有**位置 $j = 1, 2, \ldots, n$ 计算分数，得到一组：

$$[e_{i1}, e_{i2}, \ldots, e_{in}]$$

### Step 3：缩放

$$s_{ij} = \frac{e_{ij}}{\sqrt{d_k}}$$

除以 $\sqrt{d_k}$ 是为了控制点积的量级。直觉：如果 Q 和 K 的各分量是均值 0、方差 1 的独立随机变量，点积的方差就是 $d_k$，标准差是 $\sqrt{d_k}$。不除的话，当 $d_k$ 较大时点积绝对值太大，softmax 会饱和（梯度消失）。除以 $\sqrt{d_k}$ 把标准差压回 1 附近，让 softmax 工作在有效区间。

### Step 4：归一化（softmax）

$$\alpha_{ij} = \text{softmax}_j(s_{ij}) = \frac{e^{s_{ij}}}{\sum_{l=1}^n e^{s_{il}}}$$

把分数变成一组权重：非负、对所有 $j$ 求和为 1。这组权重 $[\alpha_{i1}, \alpha_{i2}, \ldots, \alpha_{in}]$ 就是位置 $i$ 的**注意力分布**——描述它对各个位置的关注程度。

### Step 5：加权求和

$$\mathbf{o}_i = \sum_{j=1}^n \alpha_{ij} \, \mathbf{v}_j$$

用注意力权重对所有位置的值向量做加权求和。结果 $\mathbf{o}_i \in \mathbb{R}^{d_v}$ 就是位置 $i$ 的注意力输出——它融合了整个序列中与自己最相关的信息。

### 完整串起来

对位置 $i$：

$$\mathbf{o}_i = \sum_{j=1}^n \text{softmax}_j\!\left(\frac{\mathbf{q}_i \cdot \mathbf{k}_j}{\sqrt{d_k}}\right) \mathbf{v}_j$$

这就是 Scaled Dot-Product Attention 对一个 token 做的全部事情。

## 二、矩阵化：所有 token 同时算

上面的推导是逐 token 的。但实际实现中，我们希望**所有 token 一起计算**——利用矩阵乘法的并行性。

### 打包成矩阵

设输入序列有 $n$ 个 token，每个 $d$ 维。把所有 token 的输入堆成矩阵 $\mathbf{X} \in \mathbb{R}^{n \times d}$（第 $i$ 行是第 $i$ 个 token 的输入向量）。

投影：

$$Q = XW^Q \in \mathbb{R}^{n \times d_k}$$
$$K = XW^K \in \mathbb{R}^{n \times d_k}$$
$$V = XW^V \in \mathbb{R}^{n \times d_v}$$

$Q$ 的第 $i$ 行 = $\mathbf{q}_i$，$K$ 的第 $j$ 行 = $\mathbf{k}_j$，$V$ 的第 $j$ 行 = $\mathbf{v}_j$。

### 批量点积

$$QK^\top \in \mathbb{R}^{n \times n}$$

$(QK^\top)_{ij}$ = $Q$ 的第 $i$ 行 · $K^\top$ 的第 $j$ 列 = $\mathbf{q}_i \cdot \mathbf{k}_j$ = 位置 $i$ 和位置 $j$ 的相关度分数。

**一次矩阵乘法，同时算出了 $n^2$ 个位置对的全部分数。** 这就是"矩阵乘法 = 批量点积"的直接应用。

![QK 转置得到 n×n 相似度矩阵](assets/11-qk-matrix.png)

### 缩放 + Softmax

$$\text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right) \in \mathbb{R}^{n \times n}$$

先除以 $\sqrt{d_k}$（逐元素），再对每一行做 softmax。结果矩阵的第 $i$ 行就是位置 $i$ 的注意力分布——$n$ 个非负权重，和为 1。

### 加权求和

$$\text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right) V \in \mathbb{R}^{n \times d_v}$$

权重矩阵（$n \times n$）乘以 $V$（$n \times d_v$），结果的第 $i$ 行 = $\sum_j \alpha_{ij} \mathbf{v}_j$——就是位置 $i$ 的注意力输出。

**一次矩阵乘法，所有位置的加权求和同时完成。**

### 完整公式

$$\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right) V$$

从左到右读这个公式：

1. $QK^\top$：所有 token 对之间的相关度（批量点积）
2. $/\sqrt{d_k}$：缩放，防止 softmax 饱和
3. $\text{softmax}(\cdot)$：行归一化，变成注意力权重
4. $\cdot\, V$：按权重提取信息（加权求和）

## 三、一个完整的数值例子

用一个极简的例子走一遍全流程。假设 $n=3$（3 个 token），$d_k = d_v = 4$。

### 输入

假设经过投影后得到：

$$Q = \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 1 & 0 & 0 \end{bmatrix}, \quad
K = \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 1 \end{bmatrix}, \quad
V = \begin{bmatrix} 1 & 2 & 3 & 4 \\ 5 & 6 & 7 & 8 \\ 9 & 10 & 11 & 12 \end{bmatrix}$$

### Step 1：$QK^\top$

$$QK^\top = \begin{bmatrix}
\mathbf{q}_1 \cdot \mathbf{k}_1 & \mathbf{q}_1 \cdot \mathbf{k}_2 & \mathbf{q}_1 \cdot \mathbf{k}_3 \\
\mathbf{q}_2 \cdot \mathbf{k}_1 & \mathbf{q}_2 \cdot \mathbf{k}_2 & \mathbf{q}_2 \cdot \mathbf{k}_3 \\
\mathbf{q}_3 \cdot \mathbf{k}_1 & \mathbf{q}_3 \cdot \mathbf{k}_2 & \mathbf{q}_3 \cdot \mathbf{k}_3
\end{bmatrix}$$

逐一计算：

- $\mathbf{q}_1 \cdot \mathbf{k}_1 = 1 \times 1 + 0 \times 0 + 1 \times 1 + 0 \times 0 = 2$
- $\mathbf{q}_1 \cdot \mathbf{k}_2 = 1 \times 0 + 0 \times 1 + 1 \times 0 + 0 \times 1 = 0$
- $\mathbf{q}_1 \cdot \mathbf{k}_3 = 1 \times 0 + 0 \times 0 + 1 \times 1 + 0 \times 1 = 1$
- $\mathbf{q}_2 \cdot \mathbf{k}_1 = 0 + 0 + 0 + 0 = 0$
- $\mathbf{q}_2 \cdot \mathbf{k}_2 = 0 + 1 + 0 + 1 = 2$
- $\mathbf{q}_2 \cdot \mathbf{k}_3 = 0 + 0 + 0 + 1 = 1$
- $\mathbf{q}_3 \cdot \mathbf{k}_1 = 1 + 0 + 0 + 0 = 1$
- $\mathbf{q}_3 \cdot \mathbf{k}_2 = 0 + 1 + 0 + 0 = 1$
- $\mathbf{q}_3 \cdot \mathbf{k}_3 = 0 + 0 + 0 + 0 = 0$

$$QK^\top = \begin{bmatrix} 2 & 0 & 1 \\ 0 & 2 & 1 \\ 1 & 1 & 0 \end{bmatrix}$$

### Step 2：除以 $\sqrt{d_k} = \sqrt{4} = 2$

$$\frac{QK^\top}{\sqrt{d_k}} = \begin{bmatrix} 1.0 & 0 & 0.5 \\ 0 & 1.0 & 0.5 \\ 0.5 & 0.5 & 0 \end{bmatrix}$$

### Step 3：对每行做 softmax

第 1 行 $[1.0, 0, 0.5]$：
$$e^{1.0} = 2.718, \quad e^0 = 1, \quad e^{0.5} = 1.649$$
$$\text{sum} = 5.367$$
$$\text{softmax} = [0.506, 0.186, 0.307]$$

第 2 行 $[0, 1.0, 0.5]$：
$$\text{softmax} = [0.186, 0.506, 0.307]$$

第 3 行 $[0.5, 0.5, 0]$：
$$e^{0.5} = 1.649, \quad e^{0.5} = 1.649, \quad e^0 = 1$$
$$\text{sum} = 4.298$$
$$\text{softmax} = [0.384, 0.384, 0.233]$$

注意力权重矩阵：

$$A = \begin{bmatrix} 0.506 & 0.186 & 0.307 \\ 0.186 & 0.506 & 0.307 \\ 0.384 & 0.384 & 0.233 \end{bmatrix}$$

解读：
- 位置 1 最关注自己（0.506），其次是位置 3（0.307），最不关注位置 2（0.186）。
- 位置 3 对位置 1 和 2 关注程度相同（0.384），对自己关注最少（0.233）。

### Step 4：乘以 V

$$\text{Output} = A \cdot V$$

位置 1 的输出（$A$ 的第 1 行 × $V$）：
$$\mathbf{o}_1 = 0.506 \times [1,2,3,4] + 0.186 \times [5,6,7,8] + 0.307 \times [9,10,11,12]$$
$$= [0.506 + 0.930 + 2.763,\; 1.012 + 1.116 + 3.070,\; 1.518 + 1.302 + 3.377,\; 2.024 + 1.488 + 3.684]$$
$$= [4.20, 5.20, 6.20, 7.20]$$

类似地算位置 2 和位置 3：

$$\mathbf{o}_2 = 0.186 \times [1,2,3,4] + 0.506 \times [5,6,7,8] + 0.307 \times [9,10,11,12]$$
$$= [0.186 + 2.530 + 2.763,\; 0.372 + 3.036 + 3.070,\; 0.558 + 3.542 + 3.377,\; 0.744 + 4.048 + 3.684]$$
$$= [5.48, 6.48, 7.48, 8.48]$$

$$\mathbf{o}_3 = 0.384 \times [1,2,3,4] + 0.384 \times [5,6,7,8] + 0.233 \times [9,10,11,12] = [4.40, 5.40, 6.40, 7.40]$$

每个位置的输出都是 $V$ 的一个加权平均——权重由 Q/K 的匹配度决定。

## 四、用 PyTorch 验证

```python
import torch
import torch.nn.functional as F

# 输入
Q = torch.tensor([[1,0,1,0],[0,1,0,1],[1,1,0,0]], dtype=torch.float)
K = torch.tensor([[1,0,1,0],[0,1,0,1],[0,0,1,1]], dtype=torch.float)
V = torch.tensor([[1,2,3,4],[5,6,7,8],[9,10,11,12]], dtype=torch.float)

d_k = Q.shape[-1]  # 4

# Scaled Dot-Product Attention
scores = Q @ K.T / (d_k ** 0.5)       # (3, 3)
weights = F.softmax(scores, dim=-1)    # (3, 3)，每行 softmax
output = weights @ V                    # (3, 4)

print("scores:\n", scores)
print("weights:\n", weights)
print("output:\n", output)
```

运行结果和手算一致——三行代码,就是完整的 Scaled Dot-Product Attention。

## 五、计算流程图

把整个过程画成数据流：

```
X (n×d)
├── × W^Q → Q (n×d_k)
├── × W^K → K (n×d_k)
└── × W^V → V (n×d_v)

Q × K^T → scores (n×n)          ← 批量点积
   ÷ √d_k → scaled_scores (n×n) ← 缩放
   softmax(每行) → weights (n×n) ← 归一化
   × V → output (n×d_v)          ← 加权求和
```

![Scaled Dot-Product Attention 计算流程](assets/11-attention-flow.png)

## 六、回看每一步用到的基础

| 公式里的操作 | 用到的基础知识 |
|-------------|---------------------|
| $QK^\top$（矩阵乘法 = 批量点积） | 点积衡量相似度、矩阵乘法 = 批量点积 |
| softmax（分数 → 权重） | softmax 把任意实数变成概率分布 |
| token ID → 嵌入向量 $X$ | 分词 + 词嵌入 |
| Q/K/V 三个投影的直觉 | 三种视角：找什么 / 被找到 / 提供什么 |
| $/\sqrt{d_k}$（为什么缩放） | 点积标准差随维度增长 |

到这里,注意力的"是什么"已经完全讲清楚了。其中"为什么偏偏除以 $\sqrt{d_k}$、而不是别的数"值得单独从方差的角度严格展开，这是另一篇的主题。

## 七、几个容易卡住的点

### Q 和 K 能不能用同一个投影矩阵？

技术上可以（叫 tied Q/K），但效果通常差。原因：Query 表达的是"需求"，Key 表达的是"特征"——需求和特征往往不是同一个东西。用不同的矩阵让模型有更大的灵活性来分别优化两者。

### Softmax 是对行做还是对列做？

**对行做。** 第 $i$ 行描述的是"位置 $i$ 对其他所有位置的注意力分配"——这些权重加起来应该等于 1。如果对列做 softmax，含义就变成了"所有位置对位置 $j$ 的关注度加起来为 1"——这不是我们要的语义。

### 输出的形状是什么？

输入 $X$ 是 $n \times d$，输出也是 $n \times d_v$。**序列长度不变**——每个位置进来一个向量，出去一个向量,只是语义被更新了（融合了上下文）。

### 自注意力 vs 交叉注意力的区别在哪

只在 Q/K/V 的来源不同:

| 类型 | Q 来自 | K/V 来自 |
|------|--------|----------|
| 自注意力 | 同一个序列 $X$ | 同一个序列 $X$ |
| 交叉注意力 | Decoder 的状态 | Encoder 的输出 |

公式完全相同,只是 $X_Q$ 和 $X_{KV}$ 不是同一个矩阵。

## 八、总结

| 步骤 | 操作 | 维度变化 | 直觉 |
|------|------|---------|------|
| 投影 | $Q=XW^Q, K=XW^K, V=XW^V$ | $(n,d) \to (n,d_k)/(n,d_v)$ | 产生三种视角 |
| 打分 | $QK^\top$ | $(n,d_k) \times (d_k,n) \to (n,n)$ | 批量计算所有位置对的相似度 |
| 缩放 | $/ \sqrt{d_k}$ | 不变 | 防止点积过大导致 softmax 饱和 |
| 归一化 | softmax（按行） | 不变 | 分数 → 概率权重 |
| 提取 | $\times V$ | $(n,n) \times (n,d_v) \to (n,d_v)$ | 按权重加权求和值向量 |

一句话收尾：**$QK^\top$ 算出"谁和谁相关"，softmax 把它变成"该关注多少"，乘 V 得到"融合了上下文的新表示"。** 这三步组合起来,就是一层自注意力的全部计算。

## 参考

- Vaswani et al., "Attention Is All You Need" (2017), Section 3.2.1 — Scaled Dot-Product Attention
- Huang et al., "An Improved Relative Self-Attention Mechanism for Transformer with Application to Music Generation" (2020) — 对注意力数值分析的补充视角
