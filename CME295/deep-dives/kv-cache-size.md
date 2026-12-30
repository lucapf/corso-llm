# Deep dive: how big the KV cache gets, and how GQA and MLA shrink it

*For S17b · 5 min · Lecture 2 (2026), 1:13:15–1:18:13; Lecture 5, 1:28:01–1:32:40*

**In the lecture:** the cache costs memory, and GQA saves a large part of it. This card counts the
gigabytes.

## The size of the cache

For every token, **every block** keeps one k and one v for each head. Take a model with the size of
Llama 2 7B: 32 blocks, 32 heads, 128 numbers per head, 2 bytes per number.

```
one token, one block:    k = 32 heads × 128  =  4,096 numbers
                         v = 32 heads × 128  =  4,096 numbers
                         k + v               =  8,192 numbers

one token, 32 blocks:    8,192 × 32          =  262,144 numbers
in bytes:                262,144 × 2         =  524,288 bytes  ≈  0.52 MB
```

About half a megabyte **per token**. So, for one text:

| Text length    | KV cache |
| -------------- | -------- |
| 4,000 tokens   | 2.1 GB   |
| 100,000 tokens | 52 GB    |

The model itself takes about 13.5 GB (6.74 billion parameters × 2 bytes). On a long text the cache
is bigger than the model, and each user needs their own cache.

## GQA: heads share k and v

In normal multi-head attention (MHA), each head has its own q, k and v. In **grouped-query
attention (GQA)**, each head keeps its own q, but a **group** of heads shares one k and one v:

```
MHA:   q1 q2 q3 q4        GQA:   q1 q2   q3 q4
       │  │  │  │                 └─┬─┘   └─┬─┘
       kv kv kv kv                  kv      kv
       4 kv to store                2 kv to store
```

The cache shrinks as the number of k, v pairs does. For the model above, at 100,000 tokens:

| Method                | k, v pairs per block | KV cache |
| --------------------- | -------------------- | -------- |
| MHA                   | 32                   | 52 GB    |
| GQA, 8 groups of 4    | 8                    | 13 GB    |
| MQA, 1 group          | 1                    | 1.6 GB   |

**MQA** (multi-query attention) is the extreme case: all the heads share one pair. It saves the most
but can lose some quality. GQA is the compromise.

**Why share k and v, not q?** Only k and v are in the cache, so sharing q would save no cache memory.

## MLA: store a compressed version

**Multi-head latent attention (MLA)**, from DeepSeek, doesn't store k and v at all. It stores one
short vector per token, and all the heads' k and v are obtained from it with learned matrices:

```
token vector → compress → short vector (stored) → expand → k and v of every head
```

DeepSeek-V3 has 128 heads of 128 numbers. For one token in one block:

```
MHA would store:   2 × 128 × 128  =  32,768 numbers
MLA stores:        512 + 64       =     576 numbers      (about 57 times fewer)
```

(The extra 64 numbers are a small separate k that carries the RoPE position.)

**Remember:** GQA stores fewer k, v pairs; MLA stores a compressed version of them.
