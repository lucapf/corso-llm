# Question guidelines (CME295 tutor)

How Claude writes every question in a session: review re-tests, self-evaluation
ladders, chain steps, prime questions. Agreed with the learner on 2026-12-21.
`../CLAUDE.md` covers the session flow, scoring and the mastery gate. This file
covers **how each question is worded**.

## The rule in one line

A question is **unambiguous** (only one reasonable reading), **specific** (one
named topic in a named setting) and asks for a **short answer of a stated form**.

## 1. One question, one answer

- One concept or one causal link per question. No "and", no "also", no "what
  does each do?".
- If the answer needs two facts, that's two questions.
- Don't bring in a second concept as a contrast or as background (2027-01-01: GQA in a KV cache
  question, a spam filter in a pretraining question; both were misleading).

## 2. Name the full setting

Every question stands alone. It names:

- **the component** (encoder self-attention, decoder cross-attention, softmax, an LSTM gate…),
- **where/when** (layer 1, one row of the score matrix, training vs inference…),
- **the example**, when there is one (write out the sentence, the tokens, the numbers),
- **the exact quantity** asked about (the vector q_it, one weight, the shape of QKᵀ…).

Don't count on "it" or "that" from earlier messages. Repeat the noun.

## 3. Say what form the answer takes

End every question with the form wanted, e.g.:

- `Answer: same / different`
- `Answer: one word` · `a number` · `a shape (rows × cols)` · `name the matrix`
- `Answer: one sentence, with a "because"`
- `Answer: goes up / goes down / stays the same`

The learner should know how much to write before starting.

**Give the form, not the options** (learner, 2026-12-21): "Answer: one word" rather
than "Answer: same / different". List options only when the question *is* a choice
between named items and leaving them out would make it ambiguous.

**Ask about the architecture, not the example** (learner, 2026-12-21): the example
sets the scene, but the answer should be a component, quantity or mechanism. Not
"which language does the encoder read?" but "what does the encoder output?".

## 4. Ask for the result OR the mechanism, never "explain"

Words like "explain", "describe", "what about…", "what happens…" let two kinds
of answer count as right. Pick one and say which:

- **Result:** "What do the softmax weights look like? Answer: near uniform / near one-hot."
- **Mechanism:** "Which operation turns the scores into weights? Answer: name it."
- **Cause:** "Why does layer 1 give the same score to both nouns? Answer: one sentence, because…"

## 5. Remove double meanings

Before sending, look for words with two readings and pin them down:

| Vague | Pinned down |
| --- | --- |
| "does the output change?" | "is the output **vector for 'cat'** the same numbers? / is it in the same **position** in the output?" |
| "is it bigger?" | "is the **variance of q·k** bigger, for d_k = 512 vs d_k = 64?" |
| "what does attention do here?" | "which token gets the largest weight in the row for 'it'?" |
| "the weights" | "the softmax weights (attention)" vs "the learned matrices W_Q/W_K/W_V" |

## 6. Chain step: give both ends

The chain step comes last and joins the links. Give the start and the end, and
ask only for the middle:

> "bigger d_k → … → W_Q stops learning. Fill in the middle links. Answer: one line of arrows."

The chain gets its own ✓ / ½ / ✗, like any step.

## 7. Score only what was asked

If the target wasn't in the question, a missing piece is the question's fault,
not the learner's. Never mark something down if the question didn't ask for it.

**A right result is ✓, even without the "because"** (learner, 2026-12-26): give the reason in
the feedback. To test the reason, make it the only thing the question asks.

## 8. When the learner says a question is ambiguous

The learner replies `?` or "ambiguous". Then:

1. Rewrite the question narrower (following rules 1–5).
2. **Don't score** the first answer; score only the answer to the rewrite.
3. Log it in the schedule: `Bad question: <original> → <rewrite> (why it was ambiguous)`.
   Repeated patterns go into the table in rule 5.

## Check before sending (every question)

- [ ] Only one thing asked?
- [ ] Component, setting, example and quantity all named?
- [ ] Answer form stated at the end?
- [ ] Could a correct answer of a *different* kind also fit? If yes, narrow it.
- [ ] Any word with two meanings ("change", "bigger", "weights", "output")? Pin it down.

## Example: before → after

**Before:** "Name the Transformer's two halves and what each does."
(Two questions, and "what each does" is open.)

**After:**

1. "The original Transformer (Vaswani et al. 2017, translation) has two stacks. What are they called? Answer: two words."
2. "What does the encoder stack output for a 10-token input sentence? Answer: how many vectors, one per what."
3. "During generation, what does the decoder stack output at each step? Answer: one phrase."
4. Chain: "source sentence → encoder → … → next target token. Fill in the middle. Answer: one line of arrows."
