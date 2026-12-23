# Positional Encoding Explained (summary + Q&A)

Written on 2026-12-23 after the S09 warm-up, around the points that were weak:
key vs value when a token moves, what R means, why one pair W_Q, W_K is enough.

## Summary

**1. Why it exists.** Self-attention is a weighted sum, and a sum ignores order.
Without positions, "cat" gets the same output in "The cat sat" and "sat cat The".

**2. Where it enters.** The position vector p is added to the embedding x
**before** the projections:

- q = (x + p)·W_Q
- k = (x + p)·W_K
- v = (x + p)·W_V

**3. What changes when a token moves.** If "sat" moves, its p changes, so both
k_sat and v_sat change. They do different jobs:

- **k_sat changes the score**: score = q_cat · k_sat. There is no v in this formula.
- **v_sat changes the content** that "cat" receives, after the softmax.

*Remember: the key decides how much, the value decides what.*

**4. What sinusoidal encoding is.** Each pair of numbers in p is the tip of a
clock hand: (sin(ω·pos), cos(ω·pos)), with angle ω·pos. Each pair has its own
speed ω: some hands turn fast, others slowly. Together they identify the position.

**5. What R means.** R is the matrix that **turns the hands forward by k
positions**: p_(pos+k) = R · p_pos. For one hand, with θ = ω·k:

```text
R = |  cos θ   sin θ |
    | -sin θ   cos θ |
```

Inside R there are ω and k, but **no pos**. The angle is ω(pos + k) − ω·pos = ω·k,
so pos cancels. For k = 2, going 3 → 5 and 10 → 12 uses the same R.

**Is it linear?** Yes. Sine and cosine are not linear in *pos*, but R is a matrix
of fixed numbers multiplying a vector, and that is always linear.

**6. Why this helps attention.** Say a head wants to "attend 2 back". Looking only
at the position part:

1. W_Q and W_K can learn to include the turn "2 back".
2. The query's hands, turned back by 2, line up with the key's hands at position pos − 2.
3. Aligned hands give a large dot product, so that token gets a high score.

For one hand, the score is cos(ω·(pos − 2 − j)), where j is the key's position.
It is highest when j = pos − 2.

**7. Why one pair W_Q, W_K is enough.** W_Q and W_K are fixed after training and
shared by all positions, so they can include only **one** turn for "2 back".

- **Real sinusoidal encoding:** the turn is the same everywhere, so one pair works
  at every position.
- **If R were different at each position:** one pair would match only one of those
  R's, and the rule would fail elsewhere.

**The chain to remember:**

> pos cancels → R depends only on the offset → W_Q, W_K learn that one turn →
> "attend 2 back" works at every position

## Questions and answers

### Q1. Is x an embedding or a token? Is tokenization part of the training?

**x is an embedding**, a vector of d_model numbers. The token is only an integer
ID; the ID picks one row of the embedding table (V × d_model), and that row is x.
The sum x + p happens once, before layer 1. Later layers receive the previous
layer's output, which already carries the position information.

**Tokenization is fixed before the model is trained:**

1. **Build the tokenizer.** An algorithm such as BPE learns which character
   sequences to merge by counting frequencies. No neural network, no gradients.
2. **Train the model.** The tokenizer is frozen. The embedding table starts random
   and is learned by backpropagation, together with W_Q, W_K, W_V and the rest.

| Piece | Learned? | How |
| --- | --- | --- |
| Tokenizer (text → IDs) | Yes, but separately | Frequency counts, before training |
| Embedding table (ID → x) | Yes | Backpropagation, with the model |
| Sinusoidal p | No | Fixed formula |

### Q2. Does softmax only normalize, or also favour the highest scores? Does only one token survive?

**It does both**, and normally **more than one token** keeps a meaningful weight.
Softmax takes the exponential of each score, then divides by the sum. The division
makes the weights add up to 1. The exponential favours high scores: each extra
point of difference multiplies the weight by e ≈ 2.7.

| Scores | Weights after softmax | Result |
| --- | --- | --- |
| 2, 1, 0 | 0.67, 0.24, 0.09 | A blend: all three contribute |
| 10, 5, 0 | 0.993, 0.007, 0.00005 | Almost one winner |

No weight becomes exactly 0, except for masked tokens in the decoder (score −∞).
The output is usually a mix of values: 0.67·v₁ + 0.24·v₂ + 0.09·v₃.

**Link to √d_k:** with a large d_k the raw scores spread far apart (second row),
softmax is nearly one-hot, gradients are close to 0, and W_Q, W_K barely learn.
Dividing by √d_k keeps the scores closer together.

**Direction:** the **query** token does the attending; the weights say how much it
takes from each **key** token's value, itself included.

### Q3. Is the same transformation applied with different values of ω?

**Yes.** p has d_model numbers = d_model/2 pairs, each a clock hand with its own ω
(256 hands for d_model = 512). The frequencies are fixed by a formula, from ω = 1
(fast) to about 1/10000 (very slow).

One hand isn't enough:

- **A fast hand** separates neighbours, but soon repeats. With ω = 1, positions 3
  and 47 look almost the same (44 positions ≈ 7 full turns).
- **A slow hand** doesn't repeat for a long time, but barely moves between
  positions 3 and 4.

So for an offset of 2, R is one large matrix with a small 2×2 rotation per hand on
its diagonal, and zeros elsewhere:

```text
R = | R(2ω₁)    0       0    |
    |   0     R(2ω₂)    0    |
    |   0       0     R(2ω₃) |
```

The angles differ from hand to hand, but none contains pos. A single hand could
also line up one or more full turns away; across many hands, only the key at
pos − 2 lines up with **all** of them.

### Q4. With a 100,000-token context, are there 100,000 precalculated R's?

**No: the model never computes R.** Each offset has its own R, but R is only a
*mathematical property* of the sinusoidal vectors. It explains why relative
positions are easy to learn; it isn't in the code.

What is computed:

- **The p vectors**, one per position (100,000 × d_model numbers), stored once or
  generated on the fly.
- **Then the usual steps:** x + p, projections, q·k, softmax, ·V.

If "attend 2 back" is useful, training adjusts W_Q and W_K so that together they act
like the R for that offset. A head learns only the few position patterns that help.

**Preview of S16 (RoPE):** many modern LLMs do rotate explicitly. Each q and k is
rotated by an angle that depends on its own position (ω·pos), so in q·k only the
offset remains. That needs one set of angles per position, not one matrix per pair
of tokens.
