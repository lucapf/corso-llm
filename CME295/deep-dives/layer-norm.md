# Deep dive: layer normalization

*For S10 and S18a · 5 min · Lecture 1 (2026), around 1:24:00, "Computational tricks"; Lecture 2,
1:18:13–1:21:09*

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

## Modern models: pre-norm (S18a)

```
post-norm (original):   LayerNorm(x + Sublayer(x))      x goes through the norm
pre-norm (modern):      x + Sublayer(Norm(x))           x is added unchanged
```

With pre-norm, nothing sits on the residual path, so the gradient flows straight back through x.

## Modern models: RMSNorm (S18a)

RMSNorm doesn't subtract the mean. It only divides by the root mean square (RMS): square the
numbers, take their mean, then the square root.

```
[ 2,  4,  6]  → RMS = √((4 + 16 + 36) / 3) = 4.32  → [0.46, 0.93, 1.39]
[20, 40, 60]  → RMS = 43.20                        → [0.46, 0.93, 1.39]
```

The scale is gone, as with layer norm, but the result is not centered on 0. It learns only a
scale, no shift. It works about as well and takes less computation.

**Remember:** modern models use pre-norm (the norm moves) and RMSNorm (the norm gets simpler).
