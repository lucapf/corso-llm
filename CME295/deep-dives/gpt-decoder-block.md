# Deep dive: inside a GPT block

*For S13 · 5 min · Lecture 2 (2026), 0:13:47–0:19:23 and 0:28:00; parameters: Lecture 1, 1:40:50*

**In the lecture:** GPT keeps only the decoder, and most parameters are in the feed-forward
layer. This card shows what is left in the block, counts it, and names the modern version of
the feed-forward layer.

## What is left in the block

The original decoder layer has three sublayers. GPT has no encoder, so cross-attention has
nothing to read and is removed. Two sublayers remain:

1. **causal self-attention:** each token reads itself and the tokens before it
2. **feed-forward (FFN):** works on each token's vector alone

GPT is this block repeated, then a linear layer and a softmax over the vocabulary.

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

The number of heads doesn't change the count: the heads split the same matrices (next section).
The input length doesn't change it either: every token uses the same matrices.

## Heads: where 128 comes from, and what W_O does

The designers choose the vector size (4,096) and the number of heads (32). Each head gets an
equal share: d_k = 4,096 / 32 = **128**. (2017 Transformer: 512 / 8 = 64.)

For one token:

```
token vector                                  1 × 4,096
   ↓  W_Q, W_K, W_V (each 4,096 × 4,096)
q, k, v                                       1 × 4,096 each
   ↓  cut each one into 32 pieces
each head gets its own q, k, v                1 × 128 each
   ↓  softmax weights × the v's of the tokens it can read
output of each head                           1 × 128
   ↓  put the 32 outputs side by side
concatenated                                  1 × 4,096   (32 × 128)
   ↓  W_O (4,096 × 4,096)
output of the layer                           1 × 4,096
```

**The cut, with small numbers** (vector size 8, 2 heads, so 8 / 2 = 4 numbers each):

```
x (8 numbers) → W_Q (8 × 8) → q = [ 5  1  0  2 | 7  3  1  4 ]
                                    └ head 1 ┘   └ head 2 ┘
```

- **Each head still starts from the whole token.** The cut comes after W_Q, and every number in q
  is computed from all the numbers of x.
- **W_O doesn't shrink anything.** The size is already back to 4,096 after the concatenation. W_O
  **mixes** the heads: each output number is a weighted sum of the results of all 32.
- **Why not give each head the full 4,096?** Cost. 32 heads of 128 cost about the same as one head
  of 4,096, and give 32 different ways of looking at the text.

## Why three matrices: SwiGLU

The 2017 FFN has two matrices: widen, apply ReLU (negative numbers become 0), shrink back.
Most modern models use **SwiGLU**, which adds a third matrix, a **gate**:

```
2017:    shrink( ReLU(widen(x)) )
SwiGLU:  shrink( Swish(gate(x)) × widen(x) )      × = number by number
```

The gate decides, from the token itself, how much of each number passes. Swish is a smooth
version of ReLU. SwiGLU is used because it gives better results in tests.

**Remember:** GPT block = causal self-attention + FFN; the FFN holds about two thirds of the
parameters.

**Later:** MoE (S15) replaces the FFN with many experts. GQA (S17) makes W_K and W_V smaller.
