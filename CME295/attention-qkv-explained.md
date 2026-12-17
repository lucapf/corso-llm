---
# Build: pandoc attention-qkv-explained.md -o attention-qkv-explained.pdf --pdf-engine=xelatex
title: "Attention in transformers"
subtitle: 'How Q, K and V relate to the embeddings, and why scores are divided by $\sqrt{d_k}$'
date: "December 2026"
papersize: a4
geometry: margin=2.4cm
fontsize: 11pt
colorlinks: true
---

# Q, K, V and the embeddings

Q, K and V are not separate embeddings. Each one is a different learned linear
projection of the same token embedding, and each has its own job in a kind of
soft lookup.

![One token through an attention layer. Purple: where to look (the Q, K path). Teal: what gets moved (the V path).](qkv-diagram.png){width=88%}

## Where the embedding comes in

Each token starts as the sum of a token embedding and a position embedding:

$$x_i = \mathrm{wte}[\text{token}_i] + \mathrm{wpe}[i], \qquad x_i \in \mathbb{R}^{d_\text{model}}$$

Stacking the $T$ tokens of a sequence gives a matrix
$X \in \mathbb{R}^{T \times d_\text{model}}$. The attention layer then computes

$$Q = X W_Q, \qquad K = X W_K, \qquad V = X W_V$$

with $W_Q, W_K \in \mathbb{R}^{d_\text{model} \times d_k}$ and
$W_V \in \mathbb{R}^{d_\text{model} \times d_v}$. Every token gets its own $q_i$,
$k_i$ and $v_i$. All three come from the same $x_i$; only the matrix is different.

"Q, K and V come from the embeddings" is exactly true only in the first layer. In
deeper layers, $x$ is the residual stream: the original embedding plus everything
earlier layers have added to it. So the Q, K and V of layer 7 are projections of an
embedding that already carries context.

## The three roles

- **Query** $q_i$: what this token is looking for.
- **Key** $k_j$: what this token offers, meaning how other tokens can find it.
- **Value** $v_j$: what this token passes on when another token attends to it.

For token $i$, attention computes

$$s_{ij} = \frac{q_i \cdot k_j}{\sqrt{d_k}}, \qquad
a_{ij} = \operatorname{softmax}_{j \le i}\left(s_{ij}\right), \qquad
o_i = \sum_{j \le i} a_{ij}\, v_j$$

and the result is added back to the residual stream: $x_i \leftarrow x_i + o_i W_O$.

Think of it as a soft dictionary lookup. A normal lookup needs an exact key match
and returns one value. Here, the query is compared against every key, and the
result is a weighted average of all the values.

Nothing in training tells $W_Q$ to be "the query". All three matrices start random
and are learned by backprop, together with the embedding table. Each matrix gets
its role only from where it sits in the formula.

## Why not compare the embeddings directly?

This is the core of the relationship. Substitute the projections into the score:

$$q_i \cdot k_j = (x_i W_Q) \cdot (x_j W_K) = x_i \, W_Q W_K^\top \, x_j^\top$$

The attention score is a learned bilinear form on the embeddings, with
$M = W_Q W_K^\top$ (of rank at most $d_k$). Comparing the raw embeddings,
$x_i \cdot x_j$, is the special case $M = I$, and it has two problems:

1. **It is symmetric.** The score from $i$ to $j$ equals the score from $j$ to $i$.
   But a pronoun looking for its noun is a different relationship from a noun
   looking for a pronoun.
2. **Each token matches itself best.** $x_i \cdot x_i = \lVert x_i \rVert^2$ is
   usually the largest score, so every token would mostly attend to itself.

Separate $W_Q$ and $W_K$ let "what I am looking for" differ from "what I am".
Each head learns its own $M$. One head might link pronouns to nouns, another might
link each token to the one before it.

$V$ is separate for a similar reason. The key decides *whether* information moves,
and the value decides *what* moves. A token can be found by one property (it is a
noun) while passing on something else (what the noun means).

## A tiny worked example

Take four hand-made features, [noun, verb, pronoun, animate], and the sequence
"cat sat it":

| token | $x$            |
|:------|:---------------|
| cat   | $[1, 0, 0, 1]$ |
| sat   | $[0, 1, 0, 0]$ |
| it    | $[0, 0, 1, 1]$ |

**Raw dot products from "it":** cat $= 1$, sat $= 0$, it $= 2$. Without
projections, "it" attends mostly to itself.

**With projections:** use $d_k = 1$, $W_Q = [0, 0, 3, 0]^\top$ (pronoun: "I am
looking for a noun") and $W_K = [1, 0, 0, 0]^\top$ (noun: "I am a noun"):

- $q_\text{it} = 3$, and $k_\text{cat} = 1$, $k_\text{sat} = 0$, $k_\text{it} = 0$
- Scores $[3, 0, 0]$, softmax $\rightarrow [0.909,\ 0.045,\ 0.045]$
- With $W_V = I$: $o_\text{it} = [0.909,\ 0.045,\ 0.045,\ 0.955]$

So "it" now receives mostly the content of "cat". Notice that the key of "cat" is a
single number (how noun-like it is), while its value carries the whole vector. The
key is the label on the drawer; the value is what is inside.

## In nanoGPT

```python
# GPT.forward: build the embedding, shape (B, T, C)
x = self.transformer.wte(idx) + self.transformer.wpe(pos)

# Block.forward: read the residual stream, add the output back
x = x + self.attn(self.ln_1(x))

# CausalSelfAttention.forward
# W_Q, W_K, W_V fused into one nn.Linear(C, 3*C)
q, k, v = self.c_attn(x).split(self.n_embd, dim=2)
# split into heads: (B, nh, T, hs)
k = k.view(B, T, self.n_head, C // self.n_head).transpose(1, 2)
# ... same for q and v
att = (q @ k.transpose(-2, -1)) * (1.0 / math.sqrt(k.size(-1)))
att = att.masked_fill(self.bias[:, :, :T, :T] == 0, float('-inf'))
att = F.softmax(att, dim=-1)
y = att @ v
# ... re-join the heads, then the output projection W_O
y = self.c_proj(y)
```

`c_attn` holds $W_Q$, $W_K$ and $W_V$ side by side in a single $C \times 3C$
matrix, so all three are computed in one matmul. The `view`/`transpose` then splits
each of q, k and v into `n_head` slices of size `hs = C // n_head`. That means each
head has its own $W_Q$, $W_K$ and $W_V$, each of shape $C \times hs$. In GPT-2
small, $768 = 12 \text{ heads} \times 64$.

The explicit attention shown here is nanoGPT's non-flash path; with flash
attention, `F.scaled_dot_product_attention` does the same computation in one call.

# Why divide the score by $\sqrt{d_k}$?

The dot product $q \cdot k$ grows with the head size: its standard deviation
scales like $\sqrt{d_k}$. Large scores push the softmax toward a one-hot output,
where the gradients are almost zero. Dividing by $\sqrt{d_k}$ brings the spread
back to about 1 for any head size.

## Where $\sqrt{d_k}$ comes from

Assume the components of $q$ and $k$ are independent, with mean 0 and variance 1.
Then

$$q \cdot k = \sum_{i=1}^{d_k} q_i k_i, \qquad
\operatorname{Var}(q_i k_i) = \mathbb{E}[q_i^2]\,\mathbb{E}[k_i^2] = 1$$

$$\operatorname{Var}(q \cdot k) = d_k \;\Rightarrow\; \operatorname{std}(q \cdot k) = \sqrt{d_k},
\qquad \operatorname{Var}\!\left(\frac{q \cdot k}{\sqrt{d_k}}\right) = 1$$

The original paper, "Attention Is All You Need", gives this same argument in a
footnote. The experiment in the appendix matches it: the measured standard
deviation of the scores was 3.99, 8.04, 15.95 and 32.04 for $d_k$ = 16, 64, 256
and 1024, which is almost exactly $\sqrt{d_k}$.

## Why large scores are a problem

Softmax only cares about differences between scores. If the scores are spread over
$\pm 8$ or $\pm 30$, the largest one wins outright and the output is close to
one-hot. The softmax Jacobian is

$$J = \frac{\partial a}{\partial s} = \operatorname{diag}(a) - a\,a^\top$$

and when $a$ is one-hot every entry of $J$ is about 0. Almost no gradient then
reaches the scores, so $W_Q$ and $W_K$ barely learn.

![Attention weights of one query over 8 keys, $d_k = 64$. The same random query and keys, with and without scaling.](sqrt-dk-chart.png){width=92%}

| key                     |     1 |     2 |     3 |     4 |     5 |     6 |     7 |     8 |
|:------------------------|------:|------:|------:|------:|------:|------:|------:|------:|
| unscaled                | 0.000 | 0.000 | 0.973 | 0.000 | 0.000 | 0.000 | 0.000 | 0.027 |
| divided by $\sqrt{64}$  | 0.064 | 0.046 | 0.349 | 0.110 | 0.087 | 0.042 | 0.079 | 0.223 |

Without scaling, key 3 gets 97% of the weight and the other keys get almost
nothing. With scaling, key 3 is still the top match, but every key keeps some
weight.

Over 2,000 random queries with 16 keys each ($\lVert J \rVert$ is the Frobenius
norm of the softmax Jacobian, averaged over queries):

| $d_k$ | scaling              | std(score) | avg max weight | $\lVert J \rVert$ |
|------:|:---------------------|-----------:|---------------:|------------------:|
|    16 | none                 |       3.99 |          0.672 |             0.285 |
|    16 | $\div\sqrt{d_k}$     |       1.00 |          0.239 |             0.302 |
|    64 | none                 |       8.04 |          0.842 |             0.176 |
|    64 | $\div\sqrt{d_k}$     |       1.01 |          0.246 |             0.305 |
|   256 | none                 |      15.95 |          0.921 |             0.102 |
|   256 | $\div\sqrt{d_k}$     |       1.00 |          0.240 |             0.304 |
|  1024 | none                 |      32.04 |          0.957 |             0.058 |
|  1024 | $\div\sqrt{d_k}$     |       1.00 |          0.245 |             0.305 |

- **Without scaling:** the bigger the head, the more one-hot the attention and the
  smaller the gradient. At $d_k = 1024$ the gradient is about 5 times smaller.
- **With scaling:** the numbers barely change with $d_k$, so the head size can
  change without the softmax behaving differently.

## Why $\sqrt{d_k}$ and not $d_k$

Dividing by $d_k$ would make the standard deviation $1/\sqrt{d_k}$, about 0.125
for $d_k = 64$. All the scores would sit near 0 and attention would start out
almost uniform: it could not tell keys apart. $\sqrt{d_k}$ is the factor that
brings the variance back to exactly 1.

## The same idea elsewhere

- **Kaiming init:** the $1/\sqrt{\text{fan\_in}}$ factor exists because a sum of
  fan_in products has variance proportional to fan_in. $q \cdot k$ is the same
  kind of sum.
- **tanh saturation:** a saturated softmax fails the same way as a saturated
  tanh. On its flat regions, almost no gradient flows back.
- **Temperature:** dividing by $\sqrt{d_k}$ is a softmax temperature of
  $\sqrt{d_k}$.

The scaling matters most at initialization. In principle the model could learn
smaller $W_Q$ and $W_K$ to soften its own scores, but if it starts in the
saturated regime, the gradients it would need for that are tiny.

Not every model uses exactly this rule:

- **$\mu$P** divides by $d_k$ instead, because after training $q$ and $k$ become
  correlated and their dot product grows closer to $d_k$.
- **QK-norm:** some large models normalize $q$ and $k$ before the dot product for
  extra stability.

# Further reading

- Vaswani et al., "Attention Is All You Need" (2017).
- Elhage et al., "A Mathematical Framework for Transformer Circuits" (Anthropic,
  2021). It treats $W_Q W_K^\top$ as the "QK circuit", which decides where to look,
  and $W_V W_O$ as the "OV circuit", which decides what gets moved.
- Yang et al., "Tensor Programs V: Tuning Large Neural Networks via Zero-Shot
  Hyperparameter Transfer" (2022), for the $\mu$P attention scaling.

# Appendix: reproducing the numbers

This script reproduces the worked example, the scaling table and the bar chart.

```python
import numpy as np

# Worked example: features [noun, verb, pronoun, animate]
X = np.array([[1, 0, 0, 1],    # cat
              [0, 1, 0, 0],    # sat
              [0, 0, 1, 1]],   # it
             dtype=float)
print("raw x_it . x_j:", X[2] @ X.T)
WQ = np.array([[0], [0], [3], [0]], float)
WK = np.array([[1], [0], [0], [0]], float)
s = (X @ WQ)[2] @ (X @ WK).T
a = np.exp(s) / np.exp(s).sum()
print("scores:", s, "weights:", a.round(3), "o_it:", (a @ X).round(3))

# Scaling experiment: 2,000 random queries, 16 keys each
rng = np.random.default_rng(0)
T, n = 16, 2000
for d in [16, 64, 256, 1024]:
    q = rng.standard_normal((n, d))
    K = rng.standard_normal((n, T, d))
    s = np.einsum("nd,ntd->nt", q, K)
    for name, scale in [("none", 1.0), ("1/sqrt(d)", d ** -0.5)]:
        z = s * scale
        a = np.exp(z - z.max(1, keepdims=True))
        a /= a.sum(1, keepdims=True)
        J = a[:, :, None] * np.eye(T) - a[:, :, None] * a[:, None, :]
        jn = np.linalg.norm(J, axis=(1, 2)).mean()
        print(f"{d:5d} {name:>9}  std={z.std():.2f}"
              f"  max_w={a.max(1).mean():.3f}  |J|={jn:.3f}")

# One query, 8 keys, d_k = 64 (the bar chart)
d = 64
q = rng.standard_normal(d)
K = rng.standard_normal((8, d))
for name, scale in [("none", 1.0), ("1/sqrt(d)", d ** -0.5)]:
    z = (K @ q) * scale
    a = np.exp(z - z.max())
    print(name, (a / a.sum()).round(3))
```
