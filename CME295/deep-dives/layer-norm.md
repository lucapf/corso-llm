# Deep dive: layer normalization

*For S10 · 5 min · Lecture 1 (2026), around 1:24:00, "Computational tricks"*

**In the lecture:** normalizing the activations with layer normalization helps training
converge. This card adds what it computes and why it helps.

## The problem

Each sublayer adds its result to the vector: x + Sublayer(x). After many layers, the
numbers in the vector can become much larger or smaller. Every layer then has to work with
inputs whose scale keeps changing during training, so training becomes slow or unstable.

## What it computes

Layer norm works on **one token's vector** at a time:

1. compute the mean and the standard deviation of the numbers inside that vector
2. subtract the mean, then divide by the standard deviation

```
[ 2,  4,  6]  → mean  4, std  1.63 → [-1.22, 0, 1.22]
[20, 40, 60]  → mean 40, std 16.33 → [-1.22, 0, 1.22]
```

The second vector is 10 times bigger, but the result is the same: the scale is gone and
the pattern stays. Two learned values per dimension (a scale and a shift) then let the
model adjust the result.

## Where it is

In the original Transformer it comes after each sublayer, encoder and decoder. It's the
"norm" in "add & norm":

LayerNorm(x + Sublayer(x))

## Why not batch norm

Batch norm computes the mean of one dimension **across the examples in the batch**, so a
token's result depends on the other sentences. Layer norm uses only the token's own vector,
so the other sentences and their length don't matter.

**Remember:** numbers drift across layers → layer norm brings each token's vector back to a
standard scale → stable training.

**Later:** S18 covers where modern models put the norm (pre-norm) and a simpler version
(RMSNorm).
