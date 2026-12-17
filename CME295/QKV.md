# Query, Key, Value (Q, K, V) — Explained Simply

> Companion to [Lecture 1, §9 — Query, Key, Value](CME295_1.md#9-query-key-value--the-search-engine-inside-a-transformer). That section says each token "learns three vectors". This file shows what they mean, where they come from, and works through an example by hand.

---

## 1. The idea in one sentence

In self-attention, every word **updates its meaning by borrowing information from the words in the sentence**.

To do that, each word needs three things: a way to **ask**, a way to **be found**, and something to **give**. Those are the Query, the Key and the Value.

---

## 2. The definitions

| Vector | Simple definition | The word is saying… |
|--------|-------------------|---------------------|
| **Query (q)** | What this word is **looking for** | "Here's what I need." |
| **Key (k)** | A **label** describing this word, so other words can find it | "Here's what I am." |
| **Value (v)** | The **information** this word hands over when it gets picked | "Here's what I give you." |

**Every word makes all three.** Each word asks its own question (q), wears its own label (k) and holds its own information (v).

### Example from the lecture

*"The animal didn't cross the street because **it** was too tired."*

- Query of **"it"**: *"I'm a pronoun. Which living thing do I refer to?"*
- Key of **"animal"**: *"I'm a noun, a living thing."*
- Key of **"street"**: *"I'm a noun, a place."*
- The query of "it" matches the key of "animal" best, so "it" takes mostly the **value of "animal"** (its meaning).

After attention, the vector for "it" carries the meaning "the tired animal".

### Analogy: a room full of people

Each person in the room:

- wears a **name tag** → the Key ("Doctor", "Chef", "Lawyer")
- has a **question** in mind → the Query ("My knee hurts")
- has **knowledge** to share → the Value (the actual medical advice)

You read every name tag, see that "Doctor" matches your question best, and listen mostly to the doctor (and a little to everyone else).

The tag "Doctor" is **not** the advice itself. That is why Key and Value are two different vectors: the key is used to **find** someone, the value is what you **receive** from them.

---

## 3. How Q, K and V are derived

Q, K and V are not extra inputs. They are **calculated from each word's own vector**.

**Step 1: start with the word's vector `x`.**
Each token is already a list of numbers: its embedding plus position information (Lecture 1, §11). In deeper layers, `x` is the output of the layer below.

**Step 2: multiply `x` by three learned matrices.**
The model owns three tables of numbers: `W_Q`, `W_K` and `W_V`. Think of them as **three lenses** for looking at the same word:

```
q = x · W_Q     ← the question this word asks
k = x · W_K     ← the label this word wears
v = x · W_V     ← the information this word shares
```

One word, three lenses, three different vectors.

**Step 3: use the same three matrices for every word.**
Inside one attention head, every word goes through the **same** `W_Q`, `W_K`, `W_V`. Words end up with different q, k, v only because they start from different `x`.

For all words at once, stack the word vectors as the rows of a matrix `X`:

```
Q = X · W_Q        K = X · W_K        V = X · W_V
```

These are exactly the Q, K, V in the lecture formula `softmax(QKᵀ / √d) · V`.

### Where do W_Q, W_K and W_V come from?

They are **learned during training**, like every other weight in the network:

1. They start as random numbers.
2. The model makes a prediction (for example, the next word).
3. When the prediction is wrong, backpropagation nudges every number in `W_Q`, `W_K`, `W_V` a little toward what would have been better.
4. After many examples, the matrices produce questions and labels that match the right words.

**Nobody tells the model what to ask.** The names describe the **job** each vector has in the formula: every `q` is compared with every `k` to get scores, and the `v`s are blended using those scores. Training finds out *which* questions and labels are useful.

### Good to know

- **Real sizes:** in the original Transformer, each `x` has 512 numbers and each head's `W_Q` is a 512 × 64 matrix, so each q has 64 numbers.
- **Multi-head attention** = several sets of lenses. Each head has its own `W_Q`, `W_K`, `W_V`, so each head can ask a different kind of question (one might find what "it" refers to, another might track subject–verb agreement).
- **Cross-attention** (Lecture 1, §13) uses the same recipe, but q comes from the decoder's vectors while k and v come from the encoder's output.

---

## 4. A tiny example you can check by hand

Made-up numbers, small enough to calculate on paper. Three words: **animal**, **street**, **it**. Each word vector has 3 numbers meaning `[is-noun, is-alive, is-pronoun]`.

(Real models use hundreds of numbers per word, and those numbers are not readable features like these.)

```
x_animal = [1, 1, 0]
x_street = [1, 0, 0]
x_it     = [0, 0, 1]
```

### The lenses (pretend training produced these)

```
W_K  (makes the label)              W_Q  (makes the question)
           noun?  alive?                       want-noun  want-alive
noun     [   1      0   ]           noun     [     0          0     ]
alive    [   0      1   ]           alive    [     0          0     ]
pronoun  [   0      0   ]           pronoun  [     1          1     ]
```

In words:

- `W_K`: "your label = how much you are a noun, and how much you are alive."
- `W_Q`: "if you are a pronoun, look for something that is a noun and alive."
- `W_V`: in this toy it copies the word's features unchanged (v = x). In a real model it is a third learned matrix.

### Step A: derive the keys and the query

Multiply the word vector by each column of the matrix and add up:

```
k_animal = [1,1,0] · W_K = [1, 1]     "noun, alive"
k_street = [1,0,0] · W_K = [1, 0]     "noun, not alive"
k_it     = [0,0,1] · W_K = [0, 0]     "nothing to advertise"

q_it     = [0,0,1] · W_Q = [1, 1]     "looking for a noun that is alive"
```

One of them spelled out: `k_animal` first number = 1·1 + 1·0 + 0·0 = **1**, second number = 1·0 + 1·1 + 0·0 = **1**.

### Step B: score the query of "it" against every key

A dot product multiplies matching positions and adds them up. A bigger result means a better match.

```
it → animal :  1·1 + 1·1 = 2
it → street :  1·1 + 1·0 = 1
it → it     :  1·0 + 1·0 = 0
```

### Step C: softmax turns the scores into percentages

```
e² = 7.39    e¹ = 2.72    e⁰ = 1.00        total = 11.11

animal = 7.39 / 11.11 = 67%
street = 2.72 / 11.11 = 24%
it     = 1.00 / 11.11 =  9%
```

### Step D: blend the values with those percentages

```
new "it" = 0.67 · [1,1,0]  +  0.24 · [1,0,0]  +  0.09 · [0,0,1]
         = [0.91, 0.67, 0.09]
```

The new "it" reads as "a noun (0.91), alive (0.67)": **it has absorbed the meaning of "animal"**.

> The real formula also divides the scores by √d before the softmax (here √2 ≈ 1.41) so they don't grow too large. That changes the percentages to 58% / 28% / 14%, but "animal" still wins.

---

## 5. Why not just use `x` for everything?

Try the example with the raw word vectors and no lenses:

```
x_it · x_animal = 0·1 + 0·1 + 1·0 = 0
x_it · x_street = 0·1 + 0·0 + 1·0 = 0
x_it · x_it     = 0·0 + 0·0 + 1·1 = 1
```

That gives 21% animal, 21% street, 58% itself. **"it" can't tell the animal from the street** and mostly looks at itself.

The reason: what a word **is** (a pronoun) differs from what it is **looking for** (a living noun). `W_Q` and `W_K` translate both into a shared "matching language" where the right pairs score high. `W_V` separately decides what a word hands over once it is picked.

One more benefit: with a single vector, the score from A to B always equals the score from B to A. Separate Q and K let the relationship go one way: "it" needs "animal" much more than "animal" needs "it".

---

## 6. The whole picture

```
                 ┌── × W_Q ──→  q   "what I'm looking for"
word vector x  ──┼── × W_K ──→  k   "what I am"
                 └── × W_V ──→  v   "what I give"

score   = q · k            for every word: how well do we match?
weights = softmax(scores)  scores → percentages that add up to 100%
output  = Σ weight × v     blend the information borrowed from each word
```

For all words at once: **Attention(Q, K, V) = softmax(QKᵀ / √d) · V**

---

## 7. Glossary

| Term | Meaning |
|------|---------|
| **x** | A token's vector (embedding + position) entering the attention layer |
| **Query (q)** | `x · W_Q`: what the token is looking for |
| **Key (k)** | `x · W_K`: the label other tokens match against |
| **Value (v)** | `x · W_V`: the information the token passes on |
| **W_Q, W_K, W_V** | Three learned weight matrices ("lenses"), shared by all tokens within one head |
| **Dot product** | Multiply two vectors position by position and add: a match score |
| **Softmax** | Turns a list of scores into percentages that add up to 100% |
| **√d** | Scaling factor; d is how many numbers q and k each contain |
| **Head** | One set of `W_Q`, `W_K`, `W_V`; multi-head attention runs several in parallel |
