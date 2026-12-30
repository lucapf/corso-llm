# Deep dive: RoPE (rotary position embedding)

*For S16b · 5 min · Lecture 2 (2026), 1:01:58–1:09:28; the step skipped in the video is at 1:07:11*

**In the lecture:** RoPE rotates q and k, and the score then depends only on the distance between
the two tokens. This card shows why, with numbers.

## The idea

RoPE adds nothing to the embeddings or to the scores. In every block, it **rotates q and k** by an
angle that grows with the token's position, and then computes the score as usual:

```
q, k  →  rotate q and k  →  score = q·k / √d_k  →  softmax  →  weights
```

v is not rotated: the position is needed to compare tokens, not in the content they pass on.

## The rotation matrix R

To turn an arrow (x, y) by an angle α, multiply it by the matrix R(α):

```
R(α) = | cos α   −sin α |
       | sin α    cos α |

new x = cos α × x  −  sin α × y
new y = sin α × x  +  cos α × y
```

In RoPE the angle is **α = position × θ**, where θ is the turn for one position. So each position
has its own R, and the same R is used for the q and the k of that token:

```
q at position m:   q_rotated = R(m × θ) · q
k at position n:   k_rotated = R(n × θ) · k
```

R has no learned numbers: only the position and θ, which is fixed.

## Example with 2 numbers

Two numbers are an arrow on a plane. Take a rotation of **30° for each position**, and start from
q = (1, 0) and k = (1, 0), two identical arrows.

**The matrix at work, for q at position 5.** The angle is 5 × 30° = 150°, with cos 150° = −0.87 and
sin 150° = 0.50:

```
R(150°) = | −0.87   −0.50 |
          |  0.50   −0.87 |

new x = −0.87 × 1  −  0.50 × 0  =  −0.87
new y =  0.50 × 1  + (−0.87) × 0  =   0.50
```

The other arrows below are computed in the same way.

**q at position 5, k at position 3 (distance 2):**

```
q turns 5 × 30° = 150°   →   (−0.87, 0.50)
k turns 3 × 30° =  90°   →   ( 0.00, 1.00)

q·k = (−0.87 × 0.00) + (0.50 × 1.00) = 0.50
```

**q at position 12, k at position 10 (distance 2 again):**

```
q turns 12 × 30° = 360°  →   (1.00,  0.00)
k turns 10 × 30° = 300°  →   (0.50, −0.87)

q·k = (1.00 × 0.50) + (0.00 × −0.87) = 0.50
```

The positions are different, the distance is the same, and **the score is the same**.

## Why it works

A rotation doesn't change the length of an arrow. So q·k depends only on the **angle between** the
two arrows:

```
5 × 30° − 3 × 30°    =  2 × 30°  =  60°
12 × 30° − 10 × 30°  =  2 × 30°  =  60°
```

The positions cancel, and only the distance is left. (If q and k start with an angle between them,
that angle is added: this is how the content still counts.)

The same thing with the matrices, for q at position m and k at position n:

```
(R(m × θ) · q) · (R(n × θ) · k)  =  q · (R((n − m) × θ) · k)
```

The two rotations become a single one, and it contains only n − m, the distance.

## With more than 2 numbers

A head's q has, for example, 128 numbers. RoPE cuts them into **64 pairs** and rotates each pair at
its own speed (its own θ, so its own small 2 × 2 matrix R), like the hands of a clock. Fast pairs separate near positions, slow pairs separate
far ones. The speeds come from a fixed formula, so **nothing is learned**.

**Remember:** RoPE rotates q and k by position, so the score depends on the distance.

**Later:** the formula gives an angle for any position, but quality drops on texts much longer than
in training. YaRN (S24) adjusts the speeds to fix that.
