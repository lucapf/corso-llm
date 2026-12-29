# Deep dive: inside a GPT block

*For S13 · 5 min · Lecture 2 (2026), 0:13:47–0:19:23 and 0:28:00; parameters: Lecture 1, 1:40:50*

**In the lecture:** GPT keeps only the decoder, and most parameters are in the feed-forward
layer. This card shows what is left in the block, looks inside the feed-forward layer and
the attention heads, and then counts the parameters.

## What is left in the block

The original decoder layer has three sublayers. GPT has no encoder, so cross-attention has
nothing to read and is removed. Two sublayers remain:

1. **causal self-attention:** each token reads itself and the tokens before it
2. **feed-forward (FFN):** works on each token's vector alone

GPT is this block repeated, then a linear layer and a softmax over the vocabulary.

## Inside the FFN

The FFN takes **one token's vector**, makes it wider, applies a non-linear function, and shrinks
it back. The same matrices are used for every token, and no token sees another one here.

**2017 version: two matrices, one path** (512 → 2,048 → 512)

```
      x: 512 numbers
            │
   widen (512 × 2,048)
            │
            ▼
      2,048 numbers
            │
   ReLU: negative numbers become 0
            │
            ▼
      2,048 numbers
            │
   shrink (2,048 × 512)
            │
            ▼
     output: 512 numbers
```

Each matrix is **fully connected**: every output number is a weighted sum of all the input
numbers. ReLU works on each number alone.

**Modern version, SwiGLU: three matrices, two parallel branches**

```
2017:    shrink( ReLU(widen(x)) )
SwiGLU:  shrink( Swish(gate(x)) × widen(x) )
```

Both branches read the same x, each with its own learned matrix, and give the same quantity of
numbers:

- **Content branch** (`widen`): computes the information itself, a list of candidate numbers about
  this token. No non-linear function is applied to them.
- **Gate branch** (`gate` + Swish): computes one control number for each candidate. Near 0 blocks
  the candidate; a large number lets it through and amplifies it.

They meet at the ×: content number 1 is multiplied by gate number 1, and so on. Then `shrink`
mixes the results back to the size of x.

**One position:** the content is 3.0. If the gate gives 0, the result is 0 (blocked). If it gives
2, the result is 6.0.

**Why it performs better than the 2017 version, in one sentence:** in the ReLU version each number
decides alone, by its own sign, whether it passes, while in SwiGLU a separate learned gate looks at
the whole token vector and decides how much of each number passes, so the FFN can express richer
functions with about the same number of parameters. (This is the usual intuition; the evidence is
that it scores better in tests.)

**Example: Llama 2 7B.** Each token is a vector of 4,096 numbers, and the FFN widens it to 11,008.
The gate branch is on the left, the content branch on the right.

```
                 x: 4,096 numbers
                        │
          ┌─────────────┴─────────────┐
          ▼                           ▼
  gate (4,096 × 11,008)      widen (4,096 × 11,008)
          │                           │
          ▼                           │
        Swish                         │
          │                           │
          ▼                           ▼
   11,008 numbers              11,008 numbers
          │                           │
          └────────────►×◄────────────┘
                        │      number by number
                        ▼
                 11,008 numbers
                        │
              shrink (11,008 × 4,096)
                        │
                        ▼
              output: 4,096 numbers
```

The comparison with the 2017 version is fair on size: with three matrices, the width is cut to
about 2/3 (11,008 instead of 4 × 4,096 = 16,384).

### What Swish does, and why only on the gate path (optional)

Swish(z) = z × sigmoid(z), a smooth version of ReLU. It works on each number alone: large
positive numbers pass almost unchanged, large negative numbers become almost 0.

| Input | ReLU | Swish |
| ----- | ---- | ----- |
| 4     | 4    | 3.93  |
| 1     | 1    | 0.73  |
| −1    | 0    | −0.27 |
| −4    | 0    | −0.07 |

The two paths have different jobs: the **gate path** decides *how much* passes, the **widen
path** carries the *content*. For one of the 11,008 positions:

| Gate, before Swish | After Swish | Content | Result               |
| ------------------ | ----------- | ------- | -------------------- |
| 4                  | 3.93        | −3      | −11.8 (passes)       |
| −4                 | −0.07       | −3      | 0.2 (almost blocked) |

- **With Swish on the content too,** −3 would become about −0.14: almost all negative content
  would be lost before the gate could decide.
- **One non-linear function is enough** to keep the FFN from being equivalent to a single matrix.
- This is the intuition, not a proof: SwiGLU was chosen because it gives better results in tests
  (Shazeer, 2020).

## How attention is split into heads

The example is again Llama 2 7B. Each token is a vector of 4,096 numbers. The designers chose to split the attention work among
**32 heads**, so the 4,096 numbers are cut into 32 equal pieces (not the 32 blocks of the model: same number by coincidence):

```
4,096 numbers / 32 heads = 128 numbers per head
```

The design, for **one token**:

```
                     token vector x: 4,096 numbers
                                  │
                      W_Q, W_K, W_V (4,096 × 4,096 each)
                                  │
                                  ▼
                     q, k, v: 4,096 numbers each
                                  │
                       cut into 32 pieces of 128
                                  │
        ┌─────────────┬───────────┴─┬─────────────┐
        ▼             ▼             ▼             ▼
   ┌─────────┐   ┌─────────┐                 ┌─────────┐
   │ head 1  │   │ head 2  │       ...       │ head 32 │
   │ numbers │   │ numbers │                 │ numbers │
   │  1–128  │   │ 129–256 │                 │3969–4096│
   └────┬────┘   └────┬────┘                 └────┬────┘
        │             │                           │
    attention     attention         ...       attention
        │             │                           │
        ▼             ▼                           ▼
   128 numbers   128 numbers        ...      128 numbers
        │             │                           │
        └─────────────┴───────────┬───────────────┘
                                  │
                       put side by side: 32 × 128
                                  ▼
                            4,096 numbers
                                  │
                         W_O (4,096 × 4,096): mix the heads
                                  ▼
                     output: 4,096 numbers
```

- **What is cut is the vector, not the text.** A head gets 128 *numbers* of every token, not 128
  tokens. All 32 heads work on all the tokens.
- **Attention inside a head:** the head compares its 128 numbers of q with its 128 numbers of k
  for each token it can read. Softmax turns the scores into weights, and the output is the
  weighted sum of the v pieces: again 128 numbers.
- **Each head starts from the whole token.** The cut comes after W_Q, W_K and W_V, and every
  number in q, k and v is computed from all 4,096 numbers of x.
- **W_O mixes the heads.** The size is already back to 4,096 before W_O, but the 32 results only
  sit side by side. After W_O, each output number is a weighted sum of all of them.
- **Why split?** 32 heads of 128 cost about the same as one head of 4,096, and give 32 different
  ways of looking at the text.

The size of one head is called **d_k** (here 128; in the 2017 Transformer 512 / 8 = 64).

## Where the parameters are

Llama 2 7B: vectors of 4,096 numbers, FFN width 11,008, 32 blocks, a **vocabulary** of 32,000
tokens (how many different tokens exist, not the length of the input).

The vocabulary size matters only at the two ends of the model. The embedding table
(32,000 × 4,096) turns each token ID into a vector of 4,096 numbers before block 1, so W_Q
receives 4,096 numbers, not 32,000:

```
token ID → embedding table (32,000 × 4,096) → vector (4,096) → W_Q (4,096 × 4,096) → query (4,096)
```

```
attention: W_Q, W_K, W_V, W_O = 4 × 4,096 × 4,096   =  67M  (33%)
FFN:       3 matrices         = 3 × 4,096 × 11,008  = 135M  (67%)
one block                                           = 202M

32 blocks                                           = 6.48B
embeddings + output layer     = 2 × 32,000 × 4,096  = 0.26B
total                                               = 6.74B  → "7B"
```

The number of heads doesn't change the count: the heads split the same matrices (section above).
The input length doesn't change it either: every token uses the same matrices.

**Remember:** GPT block = causal self-attention + FFN; the FFN holds about two thirds of the
parameters.

**Later:** MoE (S15) replaces the FFN with many experts. GQA (S17) makes W_K and W_V smaller.
