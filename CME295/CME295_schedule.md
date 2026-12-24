# CME295 — 30-Minute Daily Learning Schedule

> **Program:** ~76 sessions · 5 days/week · ~15 weeks to completion  
> **Principle:** You learn by generating, not by consuming. Close the source before you write.

---

## The Protocol (read before every session)

### Phase 1 — Retrieval Practice (Lectures 1–3, notes in `CME295_1.md`)
Your notes already exist. The goal is consolidation — not more input.

```
[2 min]  Read the assigned section(s) once. Actively, not skimming.
[10 min] Close everything. Write an explanation in plain language,
         as if teaching a smart colleague who hasn't seen this.
[8 min]  Reopen notes. Find what you missed or got wrong.
         Rewrite the gap in your own words — do not copy.
[5 min]  Ask "What would break if this worked differently?"
         Write one specific answer.
[5 min]  Answer the self-evaluation questions for this session.
         Mark each one: ✓ (can explain clearly) or ✗ (gap to revisit).
```

### Phase 2 — New Learning (Lectures 4–8, video-first)
You haven't taken notes on these yet. Watch first, then reconstruct.

```
[10 min] Watch ONE concept unit (5–10 min of video, not the full lecture).
         Stop the video when the topic visibly shifts.
[10 min] Close everything. Reconstruct what you just saw in writing.
[5 min]  Return to video. Find the gap between what you wrote and what was said.
[5 min]  Answer the self-evaluation questions for this session.
         Mark each one: ✓ or ✗.
```

**After every 10 sessions:** skim your ✗ marks and revisit those concepts before moving forward.

### Tutor rules (added 2026-12-20, full version in `../CLAUDE.md`)

- **Agenda** (2026-12-24, replaces the minute-by-minute boxes above): every session opens with a time-boxed agenda of about 30 min (topic, video or reading, recap of the previous session, questions on the topic) and closes with the real time and the weaknesses.
- **Pace and depth** (2026-12-23, full version in `../CLAUDE.md`, overrides the rules below): deep only on core architecture topics (S09, S13, S15, S16, S17, S18); every other session is light, at most 4 questions at the lecture's own depth. Reviews: at most 2 questions, no retries, each flag re-tested once. Every session covers new material.
- **One concept per question.** Claude splits each multi-part self-evaluation question into a ladder: atomic steps, one per message, then one **chain step** that joins them in one sentence. Each step gets its own ✓ / ½ / ✗.
- **Question wording** (2026-12-21, full version in `question_guidelines.md`): no ambiguity, full setting named, answer form stated at the end, chain step gives both ends. Reply `?` to an ambiguous question: it gets rewritten and isn't scored.
- **Mastery gate:** advance if every chain step is ✓; advance with a ⚠️ flag if a chain step is ½ or two or more steps are ½/✗; repeat if a chain step is ✗ or a concept is missed in 3+ sessions.
- **Next up:** every session ends with notes sections, the video segment (times from `video_chapters.md`), one extra source aimed at today's gap, and a prime question.
- **State:** this file is the single source of truth. Pull before a session; commit and push to `main` after it (desktop or mobile).

### Resources

- Course page with lecture videos: <https://cme295.stanford.edu/syllabus/>. Lecture 1 is "Stanford CME295 Transformers & LLMs | Autumn 2026 | Lecture 1 - Transformers" (Stanford Online, YouTube).
- Visual walkthroughs: Jay Alammar, *The Illustrated Transformer*; 3Blue1Brown, *Neural Networks* series, chapters on attention and transformers.
- Primary source: Vaswani et al., *Attention Is All You Need* (2017), sections 3.1–3.5.
- In this repo: `QKV.md`, `attention-qkv-explained.md`, `positional-encoding-explained.md` (optional reference).

---

## Session log

One row per sitting, from 2026-12-24. Start is written when the agenda is shown; the rest at the close. Real time leaves out breaks.

| Session | Date, start | Planned | Real | Weaknesses |
| --- | --- | --- | --- | --- |
| S09a | 2026-12-24 11:26 | 29 min | 27 min (video 1, questions 26) | FFN works on one token at a time; decoder layer has 3 sublayers (cross-attention left out at first) |
| S09b | 2026-12-24 11:55 | 26 min | 19 min (reading <1, recap 2, questions 17) | Causal mask: without it the decoder copies the next word, it doesn't memorize sentence pairs |

---

## Progress Tracker

### Phase 1 — Lecture 1: Transformers
- [X] S01 · Big Picture, Roadmap & Timeline
- [X] S02 · Tokenization
- [X] S03 · Word2Vec
- [X] S04 · RNN & LSTM
- [X] S05 · Attention
- [X] S06 · Self-Attention
- [X] S07 · Query, Key, Value
- [X] S08 · Transformer Architecture + Input Representation
- [X] S09 · Encoder + Decoder + Computational Tricks ★
- [ ] S10 · End-to-End Example + Key Takeaways (Synthesis)

### Phase 1 — Lecture 2: Large Language Models
- [ ] S11 · Recap + Transformer Variants
- [ ] S12 · BERT
- [ ] S13 · GPT + Encoder-Decoder vs Decoder-Only ★
- [ ] S14 · Scaling Laws + What is an LLM
- [ ] S15 · Mixture of Experts ★
- [ ] S16 · RoPE & Modern Positional Embeddings ★
- [ ] S17 · Sliding Window Attention + KV Cache + GQA ★
- [ ] S18 · Normalization (Pre-Norm, RMS-Norm) + Next Word Prediction + Temperature ★
- [ ] S19 · Context Window + Prompting Techniques
- [ ] S20 · Key Takeaways (Synthesis)

### Phase 1 — Lecture 3: LLM Training
- [ ] S21 · The Two-Phase Pipeline + Pre-Training Objective
- [ ] S22 · Training Data
- [ ] S23 · Training Infrastructure + Distributed Training Strategies
- [ ] S24 · Numerical Precision (BF16, mixed precision)
- [ ] S25 · Memory Optimization Tricks
- [ ] S26 · The Optimizer (Adam, AdamW, LR schedule, gradient clipping)
- [ ] S27 · Post-Training + Supervised Fine-Tuning (SFT)
- [ ] S28 · RLHF
- [ ] S29 · DPO + LoRA / QLoRA
- [ ] S30 · Evaluation + Key Takeaways (Synthesis)

### Phase 2 — Lecture 4: Reinforcement Learning with LLMs
- [ ] S31–S40 · (10 sessions, ~5–8 min per concept unit)

### Phase 2 — Lecture 5: LLM Systems
- [ ] S41–S50 · (10 sessions)

### Phase 2 — Lecture 6: AI Agents
- [ ] S51–S60 · (10 sessions)

### Phase 2 — Lecture 7: LLM Evaluation
- [ ] S61–S68 · (8 sessions)

### Phase 2 — Lecture 8: Diffusion LLMs
- [ ] S69–S76 · (8 sessions)

---

---

# PHASE 1 — LECTURE 1: TRANSFORMERS

*Source: `CME295_1.md` → Lecture 1 sections*

---

## S01 · Big Picture, Class Roadmap & Timeline
*Sections 1–3 in Lecture 1 notes*

**Before you open the notes — write from memory:**
> What problem does a Transformer solve that earlier models couldn't? What were the three key milestones between 2013 and 2017?

**Self-Evaluation Questions:**

1. **Explain:** A friend asks you "what's a Transformer and why should I care?" Give a two-sentence answer without using the word "neural network."
   - ✓ / ✗

2. **Timeline:** Without looking, name the four technologies in order that led to the Transformer, and the core problem each one was trying to solve.
   - ✓ / ✗

3. **Why it matters:** The key insight running through the entire progression from Word2Vec to Transformers is "how do we capture the meaning of words in context." Why is context so hard to capture in the first place?
   - ✓ / ✗

---

## S02 · Tokenization
*Section 4 in Lecture 1 notes*

**Before you open the notes — write from memory:**
> What is a token? Why don't we just use whole words? What is BPE and how does it build a vocabulary?

**Self-Evaluation Questions:**

1. **Explain:** Explain tokenization to someone who has never coded. Use an analogy.
   - ✓ / ✗

2. **Mechanism:** Walk through Byte Pair Encoding from scratch. What does it start with? What rule does it follow? What does it produce?
   - ✓ / ✗

3. **What breaks:** If we used one integer per complete word (no sub-word splitting), what two specific problems would we face? Be concrete.
   - ✓ / ✗

4. **Application:** You're building a system that processes medical notes. The vocabulary is full of rare Latin drug names. Would you expect a standard BPE tokenizer trained on web text to handle them well or poorly? Why?
   - ✓ / ✗

---

## S03 · Word2Vec
*Section 5 in Lecture 1 notes*

**Before you open the notes — write from memory:**
> What problem does Word2Vec solve that tokenization alone doesn't? What are CBOW and Skip-gram? Why is Word2Vec self-supervised?

**Self-Evaluation Questions:**

1. **Explain:** Explain word embeddings using only spatial/geometric language. No matrix algebra.
   - ✓ (missed "directions" — the relationships, not just distance)

2. **The magic property:** `vector("king") - vector("man") + vector("woman") ≈ vector("queen")`. Why does this work? What property of the training objective produces this?
   - ✗ — knows embeddings are learned, but missed the WHY: context-prediction objective → similar contexts = similar vectors; consistent context differences = consistent directions

3. **CBOW vs Skip-gram:** What is the task each one is trained on? Which works better for rare words, and intuitively why?
   - ✓ (CBOW predicts the MIDDLE word, not the next word)

4. **What breaks:** Word2Vec gives each word a single fixed vector. Write down one sentence where this causes a problem. What would the model get wrong?
   - ✓ on retry (first try confused word order with polysemy; "bank" example is the right one)

---

## S04 · RNN & LSTM
*Section 6 in Lecture 1 notes*

**Before you open the notes — write from memory:**
> What is a hidden state? What is the vanishing gradient problem? What three gates does an LSTM add, and what does each one do?

**Self-Evaluation Questions:**

1. **Explain:** Explain what an RNN does using only the notepad analogy. What information is on the notepad? When does it get updated? When does it get lost?
   - ✗ — hidden state = fixed-size summary, updated at EVERY token, blended (not a queue)

2. **Vanishing gradient:** Why does the signal from the first word in a 1000-word sentence get "diluted" by the time the model processes the last word? Use an analogy, not math.
   - ✗ — need an analogy (telephone game) + vanishing gradient is a LEARNING failure, not just memory

3. **LSTM gates:** Name the three gates, their function, and use the whiteboard analogy to explain how they interact.
   - ✗ — know the 3 names + forget gate; missed input = write new, output = expose part of memory, and the CELL STATE as gradient highway

4. **Why we moved on:** Even LSTMs have two fundamental limits. Name them. These limits directly motivate what comes next — what?
   - ✗ — limits: still-limited memory + sequential processing; attention fixes the bottleneck, NOT sequential processing (self-attention does)

---

## S05 · Attention
*Section 7 in Lecture 1 notes*

**Before you open the notes — write from memory:**
> What was the bottleneck in RNN encoder-decoder translation? What does attention allow the decoder to do instead?

**Self-Evaluation Questions:**

1. **Explain:** Explain the attention mechanism using the highlighting/re-reading analogy. Be specific about what the "highlighter" is and when you use it.
   - ✗ — right idea (re-read + focus), but never named the highlighter = attention WEIGHTS, recomputed at EVERY decoding step

2. **The bottleneck:** What is a "context vector" in the old RNN approach? Why is compressing a whole sentence into one fixed-size vector a problem?
   - ✗ on first try — bottleneck = whole sentence squeezed into ONE fixed-size vector (not sequential processing); recency bias is a consequence

3. **Mechanism:** When the decoder is generating the French word for "cat," where in the English sentence does it focus? How does that focusing actually work computationally?
   - ✗ — got dot-product similarity; missed softmax → weights, weighted sum → per-step context vector, and output layer → vocabulary probabilities

4. **Connection:** How is attention related to the vanishing gradient problem in RNNs? Does attention solve it or avoid it?
   - ✓ (attention AVOIDS vanishing gradient via a shortcut path; RNN chain inside still vanishes)

---

## S06 · Self-Attention
*Section 8 in Lecture 1 notes*

**Before you open the notes — write from memory:**
> What is the difference between attention and self-attention? Why is self-attention parallelizable when RNNs are not?

**Self-Evaluation Questions:**

1. **Explain:** What does "every word attends to every other word" mean concretely? Use the pronoun resolution example ("it was too tired").
   - ✗ (close) — mechanism now right (q·k → softmax → weighted blend of v, all at once: S05 gap fixed); missed: plain self-attention looks BOTH ways + at itself (look-back only = causal mask, decoders); "noun" isn't the clue (street is a noun too), "tired" is, so resolving "it" takes ≥2 layers; EVERY word gets a new vector (output ≠ next token)

2. **Key property — parallelism:** Why can self-attention process all tokens simultaneously while an RNN cannot? What specific architectural feature is responsible?
   - ✓ — layer 2 must wait for layer 1, so the chain runs through layers (fixed, e.g. 12), not words (grows with the text); warm-up blamed "no explicit order", which is wrong: the cause is that no output depends on another output in the same layer

3. **Long-range dependencies:** Give an example sentence (different from the notes) where knowing a word's meaning requires information from far away in the sentence. How would self-attention handle it? How would an LSTM handle it?
   - ✗ — good flip pair (puppy on the bed: it was sleepy / huge; fixes: never "it" for a person, put the linked words far apart); said distance damps self-attention, but that's the RNN: self-attention = 1 direct link (q_it · k_puppy); LSTM: never named the gates (input writes, forget keeps, output shows; cₜ = fₜ·cₜ₋₁ + iₜ·new), S04 Q3 gap again

4. **What breaks:** If you removed self-attention and went back to a fixed Word2Vec-style embedding for each word, what would you lose specifically?
   - ✗ — said "positional information", which is wrong: self-attention has no sense of order (positional encoding adds it, S08); answer: you lose CONTEXT, so "it" / "bank" get the same vector in every sentence

**Review drill (2026-12-18):** closed-book recheck of the S06 gaps.

- ✓ Output: a new, context-aware vector for EVERY word, not the next token (old S07 review flag cleared)
- ✓ Direction: plain self-attention looks both ways; decoders add a causal mask (scores for later words → −∞ before softmax → weight 0)
- ✓ Distance: one direct step (q_it · k_puppy), no weakening with distance; what does matter is how many words compete in the softmax
- ✓ What breaks: you lose CONTEXT, not position (position comes from positional encoding; self-attention alone is order-blind)
- ✓ Calculation (S05 Q3 gap): scores → ÷√d_k → softmax (one weight per word, sum 1) → blend of the values = ONE vector per word; first try scaled all of V by one weight
- ✗ Two layers, clue first: answered backwards ("layer 1 links it to trophy"); layer 1 can't choose (same q_it and keys in "too big" and "too small"), so layer 1 brings "big"/"small" into "it" and layer 2 uses it to find the noun
- ½ LSTM gates (3rd miss, after S04 Q3 and S06 Q3): names and forget gate right; input/output described as content, but gates are 0–1 dials: input writes, forget keeps, output shows
- ✗ Softmax gap: a smaller gap between scores gives flatter weights (winner/loser = e^gap); bigger dot products → more peaked softmax, see S07 Q3 (√d)
- ? Attends to itself: the diagonal is never masked (first decoder token gives itself 100%); probably fixed, not confirmed. The drill question got a cross-attention answer: self-attention = own tokens + mask, cross-attention = decoder → encoder output, no mask
- Misconception fixed: W_q, W_k, W_v are shared by all tokens (one set per head per layer), not one row per token
- Pattern: calculations right, but explain/why answers skipped or shortened (9 of the 10 ✗ in S04–S06); a "why" answer needs a "because" + a cause

---

## S07 · Query, Key, Value
> ⚠️ **Review flag:** Before this session, re-test two gaps from the 2026-12-18 review drill (details under S06). (1) "The trophy didn't fit in the suitcase because it was too big / too small": why does resolving "it" take ≥2 layers? (Clue first: layer 1 brings "big"/"small" into "it", layer 2 uses it to find the noun. Answered backwards in the drill.) (2) The three LSTM gates as 0–1 dials (input writes, forget keeps, output shows). Missed in S04 Q3, S06 Q3 and the drill; if missed again, redo S04 before the S10 review.
*Section 9 in Lecture 1 notes*

**Review re-test (2026-12-19):**

- ½ Trophy, ≥2 layers: order now right (layer 1 brings "big"/"small" into "it", layer 2 finds the noun); missing WHY layer 1 can't choose: q_it and the keys of trophy/suitcase are identical in both sentences, so the scores are identical; also "too small" → suitcase, not trophy (the referent flips)
- ½ LSTM gates (**4th miss**, after S04 Q3, S06 Q3, drill): names right, forget gate right; input gate given no job (how much new candidate to WRITE); output gate described as content again (it's a dial: h_t = o_t · tanh(c_t), how much memory to SHOW); never said gates are sigmoid 0–1 values that only scale, never create content → ~~redo S04 before the S10 review~~ dropped by the learner (2026-12-21): LSTM internals aren't needed; focus on the Transformer architecture. Don't re-test LSTM gates.

**Before you open the notes — write from memory:**
> What are Q, K, V? What role does each play? Write out the attention formula from memory and explain each term.

- mostly ✓ — Q = what I look for, K = what I am, V = what I give; formula right (√d_k); QKᵀ = affinity scores ✓; √d called "only a normalization vector" (it's a scalar, and no why); softmax acts ROW by row (each row sums to 1), not on "everything"

**Self-Evaluation Questions:**

1. **Explain:** Explain Q, K, V to someone who understands how a search engine works, using only that analogy.
   - ½ — used SQL instead (fine); Q = WHERE criteria ✓; K is the matched COLUMN (one key per row), not "the values in the table"; V is the row CONTENT, not the result (the result is the attention output); break: SQL = hard match → a list of rows, attention = soft match → ONE vector, a weighted blend of ALL values; weights come from Q·K only, V plays no part; missing why: soft because softmax is differentiable (a hard top-1 has no gradient, W_q/W_k couldn't learn)

2. **The formula:** `Attention(Q,K,V) = softmax(QKᵀ / √d) · V`. Walk through this left to right: what does each operation do in plain words?
   - ½ — asked with shapes: QKᵀ n×n ✓ (row i = word i's scores vs every key, itself included); ÷√d_k n×n ✓; softmax ✗: shape stays n×n (wrote 1×n), and it gives WEIGHTS (how much to take from each word), no meaning blended yet; ·V ✓ per row 1×d_v, full output n×d_v = one new vector per word. Softmax says HOW MUCH, ·V TAKES it

3. **Scaling factor:** Why do we divide by √d? What goes wrong if we don't?
   - ✗ — link 1 ½ (sum of d_k terms → variance d_k, std √d_k; dividing by √d_k brings it back to ~1), links 2–3 missing; gap rewrite fixed link 2 (softmax depends exponentially on the gaps, e^gap → near one-hot) but link 3 still missing twice: saturated softmax → gradients ≈ 0 → W_q/W_k stop learning. Chain: bigger d_k → bigger scores → bigger gaps → near one-hot → vanishing gradients → no learning

4. **Multi-head:** What is the point of running attention multiple times in parallel with different learned projections? Give a concrete example of what two different heads might specialize in.
   - ½ — "different perspectives, each head its own W_q/W_k/W_v" ✓ (the architecture fixes the heads, training makes them specialize); missing WHY: a softmax row sums to 1 = one fixed budget per head, so a word that needs two things (verb → subject AND nearby context) gets them averaged into a blur; each head has its own budget; no example given (e.g. head A syntax "was" → "cat", head B coreference "it" → "trophy"; also previous-token, matching-bracket heads); outputs concatenated then mixed by W_o

5. **Application:** You're building a code completion tool. A variable is defined on line 1 and used on line 50. Walk through how Q/K/V attention would (in principle) connect these two locations.
   - ½ — query ✓ ("where is `total` defined?"); attention is over TOKENS, not lines; key of line 1's `total` must encode "I'm the name `total` at a definition point"; value ✗ (confused with output): it delivers info about the variable (what it holds, type), blended into line 50's output; distance ½: explained why OTHER tokens fade (softmax), but asked why 49 lines don't matter: one direct q·k step, no 49-step chain as in an RNN; only softmax competition matters

**Pattern (S07):** unchanged since S04: mechanics right, but the why / final consequence dropped; 4 of 5 questions skipped a required part. Before submitting, check every part the question asks for is answered.

---

## S08 · Transformer Architecture + Input Representation
> ⚠️ **Review flag:** Before this session, re-say from S07 (closed-book, one line each, with a "because"): (1) why layer 1 can't resolve "it" in the trophy pair (q_it identical in both sentences); (2) what a saturated softmax does to training (gradients ≈ 0 → W_q/W_k stop learning); (3) why one attention head isn't enough (each softmax row sums to 1 = one budget), with a two-head example.
*Sections 10–11 in Lecture 1 notes*

**Review re-test (2026-12-20), first session with the one-concept ladder:**

- ✓ Trophy pair: (a) q_it identical in layer 1 (same token + position) ✓; (b) keys of trophy/suitcase identical too, score = q·k ✓; scores don't differ → layer 1 can't choose ✓. (Question (b) was badly bundled; fixed the rule in CLAUDE.md.)
- ✓ Saturated softmax: (a) ½ described the mechanism (variance d_k, ÷√d_k), not the result: near one-hot; (b) gradients ≈ 0 ✓; (c) ✗ "weights go to −∞" → after hint ✓ (update = lr × grad ≈ 0, W_q/W_k stop learning); chain ✓ "no √d_k → scores far apart → softmax 0/1 → gradients 0 → W_q/W_k stay at their random init"
- ✓ Multi-head: (a) row sums to 1 ✓; (b) ✗ "only one word wins, depends on V" → after hint ✓ 0.5/0.5; (c) blend ✓ (the blend comes from ·V, softmax only gives weights); (d) ½ own budget per head ✓ but "average the heads" ✗: averaging brings back the blur, heads are CONCATENATED then mixed by W_o; (e) example ✓ "teddy bear … it is too big": head 1 → "too big", head 2 → "teddy bear"; chain ✓
- Keep in mind (no flag): weights come from Q·K, never V; heads are concatenated, not averaged.

**Gate:** all three S07 flags closed (every chain ✓). S08 content not started yet; session ended after the warm-up.

**S08 session (2026-12-21), one-concept ladder, wording per `question_guidelines.md`:**

- **Q1 Architecture:** (a) encoder / decoder ✓; (b) encoder reads the source ✓; (c) one vector per token (n × d_model) ✓; (d) cross-attention ✓; (e) Q from the decoder ✓; (f) masked self-attention sees positions ≤ t ✓; **chain ½**: had encoder → n × d_model and [SOS] → Q → cross-attention, but never linked the encoder matrix into it → after hint ✓ (projected to **K, V**). Also missed: masked self-attention comes *before* cross-attention; prediction = linear + softmax.
- **Q2 Positional encoding:** (a) shuffle, no PE → "cat" output equal ✓; (b) same three (k, v) pairs ✓; (c) commutativity of the sum ✓ (= permutation equivariance); (d) x + p, a sum ✓; (e) q = (x + p)·W_Q ✓; **chain ½**: "sat moves → its value changes → cat gets a different weight": the weight comes from the **key**, not the value → after hint ✓.
- **Q3 Sinusoidal:** (a) 0 parameters ✓; (b) learned table has no row 513 ✓; (c) sinusoidal computable at any pos, fixed formula ✓ (caveat: computable ≠ extrapolates well → RoPE); (d) rotation ✓; (e) ✗ "depends on frequency" → after hint ✓ same rotation for the same k at any pos; **chain ½**: saw that the rotation can be absorbed into W_Q/W_K, but the "because" for "same weights at every position" was backwards ("can't be generalized"). Correct: R(ω·k) depends only on k, not pos → one W learns "attend 2 back" everywhere.
- **Q4 Embeddings vs Word2Vec:** (a) V × d_model ✓; (b) backpropagation, trained end-to-end (Word2Vec: separate objective) ✓; (c) "bank" gets the same row in both sentences ✓; **chain ✓**: self-attention to different neighbours → different weighted sums → contextual vectors.
- **Bad questions (rewritten, not scored):** Q2b "what happens to the set of (k, v) pairs" → learner asked "still no PE? is the key the token id?" → rewrote with the setting restated and k = x·W_K spelled out. Q3 chain used "PE" after calling it p in Q2 → rewrote with p only.
- **Learner feedback:** Q1b ("which language does the encoder read") tested the example, not the architecture: anchor questions on components, not on example details. After Q1f: don't list answer options; state only the form ("one word", "one line").

**Gate: Advance with flag.** Three chain steps ½ (all fixed after a hint), same pattern as before: mechanics right, the last *why* link slips. Flags added to S09 and S10.

**Next up (S09):**

- **Notes:** `CME295_1.md` §12 The Transformer Encoder, §13 The Transformer Decoder, §14 Computational Tricks.
- **Video:** Lecture 1, 1:16:27–1:27:35, chapters "Transformer Encoder" to "Computational tricks" (11 min): from the encoder layer (multi-head self-attention, FFN, layer norm and residual connections) through the decoder (masked self-attention, cross-attention, FFN) and the computational tricks (scaled dot product, dropout, weight tying, layer norm vs batch norm).
- **Extra (optional), for today's Q3 gap:** Amirhossein Kazemnejad, "Transformer Architecture: The Positional Encoding" (blog), the part proving that PE(pos + k) is a linear function of PE(pos).
- **Prime question:** each encoder layer computes x + Sublayer(x). In a 6-layer encoder, delete the "+ x" everywhere. During training, what happens to the gradient that reaches layer 1? Answer: one short phrase. Guess before reading.
- **First question after reading:** one encoder layer has two sublayers. What is the first one called? Answer: its name.

**Before you open the notes — write from memory:**
> Draw the high-level Transformer structure (encoder, decoder). What two things happen to a token before it enters the first layer? What is positional encoding and why do we need it?

**Self-Evaluation Questions:**

1. **Architecture map:** Describe the Transformer's two halves in one sentence each. What is the role of each half?
   - ✓ / ✗

2. **Positional encoding:** Why does self-attention have no built-in sense of order? What would happen if you fed the words "The cat sat" vs "sat cat The" into self-attention with no positional encoding?
   - ✓ / ✗

3. **Sinusoidal encoding:** What two properties does the sine/cosine positional encoding have that make it useful? You don't need the formula — describe the properties.
   - ✓ / ✗

4. **Connection:** Token embeddings and Word2Vec both produce a vector for each token. What is the key difference between them?
   - ✓ / ✗

---

## S09 · Encoder + Decoder + Computational Tricks
> Review of the S08 flags done on 2026-12-23 (below). Start directly with the new material.
*Sections 12–14 in Lecture 1 notes*

**Review warm-up (2026-12-23), the three S08 flags:**

- **1 Cross-attention:** (a) K, V come from the encoder output ✓; (b) ½ gave why the decoder needs the encoder output at all, not the job of the keys → after hint ✓ ("information needed for the token to be discovered by the query"); **chain ½**: QKᵀ/√d → softmax → ·V with all shapes right, but skipped the first link (x·W_Q → Q, E·W_K → K, E·W_V → V). Learner had written K·Qᵀ (n × 1) and spotted that it doesn't fit V: fixed to Q·Kᵀ (1 × n).
- **2 Shuffle with PE:** (a) ½ "key and value both changed" as the cause of the new score → after hint ✗ (said the score changes if only v_sat changes; wrote v = v + pos) → re-taught: p is added to x before the projections, v is not in the score; (b) numeric q·k ½ (said 4, correct 5; no working shown); (c) numeric with new k and v ✓ (9); **chain ½** stopped at k_sat → after hint ✓ through to the output, weight path and value path kept separate.
- **3 Sinusoidal:** (a) ✗ "no, not a linear transformation" → after hint ✓ (turn = 2ω, pos cancels); **chain ½**: the rotation is absorbed by W_Q/W_K ✓, but not why one pair is enough everywhere → after hint ½: gave the right reason (R depends only on the difference) but answered "yes" to the counterfactual where R differs by position.
- **Bad question:** chain 1 "encoder output → … → one output vector" → rewritten asking for operations only, with E and x named (it was unclear whether shapes or operations were wanted).

**Status:** warm-up done; 1 and 2 recovered after hints, 3 still weak. Only the cross-attention chain is re-tested in S10. No need to repeat the warm-up.

**S09a (2026-12-24), encoder and decoder layers:** video item took 1 min on the clock (not confirmed whether the video was watched).

- **Q1** first encoder sublayer = multi-head self-attention ✓
- **Q2** which vectors the FFN uses for "cat" ½: answered z_sat; after the answer was shown, gave the right reason (only z_cat, the FFN doesn't mix tokens).
- **Q3** y = x + f(x), f′ = 0.01 → dy/dx = 1.01 ✓ (read it as x kept intact in the forward pass; added: the gradient is kept too).
- **Chain (decoder layer) ½:** gave the encoder layer, cross-attention and "masked" missing → after hint ✓ masked self-attention → cross-attention → FFN, add & norm after each. Wrote "cross self attention": the name is cross-attention (Q from the decoder, K and V from the encoder).
- **Learner question:** does the FFN generate K and V for the decoder? No: it outputs one vector per token (E); each decoder layer's cross-attention computes K = E·W_K, V = E·W_V.
- **Bad question (not scored):** Q2 "how many of the three input vectors does it use" → read as the three vectors Q, K, V → rewrote with one named vector per token (z_The, z_cat, z_sat).

**Gate:** S09 stays open, continue with S09b.

**Next up (S09b), causal mask and computational tricks:**

- **Notes:** `CME295_1.md` §13 (masked self-attention) and §14 Computational Tricks.
- **Video:** Lecture 1, 1:16:27–1:27:35, "Transformer Encoder" to "Computational tricks", if not watched yet.
- **Extra (optional), for today's gap:** Jay Alammar, *The Illustrated Transformer*, the parts on the encoder and decoder layers.
- **Prime question:** during training the decoder receives the whole correct translation at once. Without the causal mask, how could it predict the next word without learning to translate? Answer: one short sentence.

**S09b (2026-12-24), causal mask:** reading item took under 1 min on the clock. The tutor had linked the 2025 edition of the video by mistake (S09a too); times corrected to the 2026 edition the same day.

- **Recap 1** three decoder sublayers in order ✓ (flag closed; still says "cross self attention").
- **Recap 2** change z_sat → FFN output for "cat" is the same ✓
- **Q1** no mask, position "Le": which token gives the prediction away ½: "Le", then after hint "cat" (right word, but the token in the decoder input is "chat").
- **Q2** layer norm: not scored. The learner said it wasn't in the video; a short summary was given, then the topic was dropped to keep the pace. Layer norm returns in S18. Weight tying and dropout: summarized, no questions.
- **Chain ½** no mask → … → bad translations: direct access to the translation, so no need to predict ✓; then said the decoder memorizes sentence pairs and fails on unseen sentences ✗. Correct: it learns to copy the next word from its input; at inference that word doesn't exist yet, so there is nothing to copy.
- **Learner rule:** skip content that isn't in the video unless it's essential (now in CLAUDE.md).

**Gate: Advance with flag** (chain ½). One causal mask question added to S10.

**Next up (S10), end-to-end example:**

- **Video:** Lecture 1, 1:27:35–1:44:28, "End-to-end example" (17 min).
- **Deep dive:** `deep-dives/layer-norm.md` (5 min). With it, S10 has 3 questions, one of them on the card.
- **Notes:** `CME295_1.md` §15 End-to-End Example, §16 Key Takeaways.
- **Extra (optional), for today's gap:** Jay Alammar, *The Illustrated GPT-2*, the part on masked self-attention.
- **Prime question:** when the decoder generates the first French word, which single token is in its input? Answer: its name.

**Before you open the notes — write from memory:**
> What two sub-layers does each encoder layer contain? What is the purpose of residual connections? What is the causal mask in the decoder and why is it needed?

**Self-Evaluation Questions:**

1. **Encoder layer:** Walk through one encoder layer step by step: what goes in, what happens in each sub-layer, what comes out.
   - ✓ / ✗

2. **Residual connections:** Explain residual connections using an analogy. What specific problem do they solve in deep networks?
   - ✓ / ✗

3. **Decoder vs Encoder:** The decoder has three sub-layers; the encoder has two. What is the third sub-layer in the decoder? Why is it needed? Where do its Q and K/V come from?
   - ✓ / ✗

4. **Causal mask:** Why can't the decoder see future tokens during training? What would happen if it could?
   - ✓ / ✗

5. **Scaling factor (√d):** This was covered in Q/K/V but applied again here. Confirm you can explain it without notes in one sentence.
   - ✓ / ✗

---

## S10 · End-to-End Example + Key Takeaways (Synthesis)
> ⚠️ **Review flag (from S09), one question only:** without the causal mask, what does the decoder copy in training, and why can't it at inference? (Ask one link only.)
>
> ⚠️ **Review flag (from S08), one question only:** the cross-attention chain (x → Q; encoder output → K, V → weights → output). The shuffle and sinusoidal re-tests were dropped on 2026-12-23 to keep the pace.
*Sections 15–16 in Lecture 1 notes*

**This is a synthesis session. No new reading. Close your notes.**

**Before anything — from memory, fill in this pipeline:**
```
Raw text
  ↓ [step name + what it does]
  ↓ [step name + what it does]
  ↓ [step name + what it does]
  ↓ [step name + what it does]
  ↓ [step name + what it does]
  ↓ [step name + what it does]
  ↓ Output token prediction
```
Then open notes and check.

**Self-Evaluation Questions:**

1. **End-to-end trace:** Translate "The dog runs" to French. Walk through every step from raw text to the first output token, naming each operation. You can be brief — but every step must be named.
   - ✓ / ✗

2. **RNN vs Transformer comparison:** Complete this table from memory:

   | Property | RNN/LSTM | Transformer |
   |---|---|---|
   | Parallelizable? | | |
   | Long-range dependencies | | |
   | Scales with data/compute | | |

   - ✓ / ✗

3. **The key insight:** "Attention is all you need." In your own words, what claim does this title make? What does it mean to say you don't need recurrence?
   - ✓ / ✗

4. **Explain to a colleague:** You have 90 seconds. How do you explain what a Transformer is and why it matters to a smart engineer who works in a completely different field?
   - ✓ / ✗

---

---

# PHASE 1 — LECTURE 2: LARGE LANGUAGE MODELS

*Source: `CME295_1.md` → Lecture 2 sections*

---

## S11 · Recap + Transformer Variants
*Sections 1–2 in Lecture 2 notes*

**Before you open the notes — write from memory:**
> Give the five-sentence summary of Lecture 1. What happens when you remove the encoder from a Transformer? What happens when you remove the decoder?

**Self-Evaluation Questions:**

1. **Recap:** State the five core points from Lecture 1 in your own words. No looking.
   - ✓ / ✗

2. **Encoder-only:** If you remove the decoder, what does the remaining model do well? What can it no longer do?
   - ✓ / ✗

3. **Decoder-only:** If you remove the encoder (and cross-attention), what does the remaining model do? What does it lose?
   - ✓ / ✗

---

## S12 · BERT
*Section 3 in Lecture 2 notes*

**Before you open the notes — write from memory:**
> What is BERT? What is the CLS token? What two proxy tasks does BERT use for pre-training? What is fine-tuning?

**Self-Evaluation Questions:**

1. **Explain:** Explain BERT's two-stage training (pre-train → fine-tune) using an analogy: what does each stage correspond to in a person's education?
   - ✓ / ✗

2. **CLS token:** What is the CLS token and why does it end up carrying information about the whole sentence? What property of the encoder makes this work?
   - ✓ / ✗

3. **MLM task:** Explain Masked Language Modeling. What specifically does the model have to learn to do well at this task? Why does solving it produce useful representations?
   - ✓ / ✗

4. **What breaks:** If you used a decoder-only (GPT-style) architecture for BERT's MLM task, it wouldn't work. Why not?
   - ✓ / ✗

---

## S13 · GPT + Encoder-Decoder vs Decoder-Only
*Sections 4–5 in Lecture 2 notes*

**Before you open the notes — write from memory:**
> What is GPT? What sub-layer from the original decoder does GPT remove, and why? What does "text-to-text" mean?

**Self-Evaluation Questions:**

1. **GPT vs BERT:** Complete from memory:
   | | BERT | GPT |
   |---|---|---|
   | Architecture | | |
   | Attention direction | | |
   | Training task | | |
   | Good for | | |
   - ✓ / ✗

2. **Text-to-text:** Explain how GPT frames sentiment analysis (positive/negative) as a text generation problem. Write out the actual prompt format.
   - ✓ / ✗

3. **Why decoder-only won:** Encoder-decoder is still used for translation. But for general LLMs, decoder-only won. What single property makes decoder-only more universal?
   - ✓ / ✗

4. **Application:** You're designing a system that takes a legal document and classifies its risk level. Would you reach for a BERT-style or GPT-style model first? Why?
   - ✓ / ✗

---

## S14 · Scaling Laws + What is an LLM
*Sections 6–7 in Lecture 2 notes*

**Before you open the notes — write from memory:**
> What is a scaling law? What did the Chinchilla paper find? What is the optimal ratio of parameters to training tokens?

**Self-Evaluation Questions:**

1. **Scaling law intuition:** What does it mean for model performance to follow a "scaling law"? What two quantities drive it?
   - ✓ / ✗

2. **Chinchilla insight:** Most 2022 models were "undertrained." What does that mean concretely? What was the recommended fix?
   - ✓ / ✗

3. **FLOPs vs FLOP/s:** Distinguish these two terms precisely. Which one measures training cost? Which measures hardware speed?
   - ✓ / ✗

4. **Precise definition:** Give a precise, complete definition of "LLM" covering: what it does, what "large" means, and what architecture it uses.
   - ✓ / ✗

---

## S15 · Mixture of Experts
*Section 8 in Lecture 2 notes*

**Before you open the notes — write from memory:**
> What is the core idea of MoE? What is the routing problem? What is routing collapse and how is it fixed? Where in the architecture do experts live?

**Self-Evaluation Questions:**

1. **Explain:** Explain Sparse MoE to someone who understands standard LLMs. Use the specialist-in-the-building analogy.
   - ✓ / ✗

2. **Dense vs Sparse:** What is the difference between dense and sparse MoE? Why does sparse win in practice?
   - ✓ / ✗

3. **Routing collapse:** Describe the failure mode step by step. Why is it self-reinforcing? What is the fix?
   - ✓ / ✗

4. **Architecture placement:** Experts replace which sub-layer? Why that one and not the attention layer?
   - ✓ / ✗

5. **What breaks:** If you doubled the number of experts but kept the top-K at 2, what happens to: (a) total parameter count, (b) compute per token, (c) memory footprint?
   - ✓ / ✗

---

## S16 · RoPE & Modern Positional Embeddings
*Section 9 in Lecture 2 notes*

**Before you open the notes — write from memory:**
> What two problems do original positional embeddings have? Explain the core idea of RoPE using geometric language.

**Self-Evaluation Questions:**

1. **Problem with learned embeddings:** Why can't a model trained on sequences up to length 4096 handle position 5000?
   - ✓ / ✗

2. **Problem with sinusoidal embeddings:** Where do sinusoidal encodings get applied in the original Transformer? Why is this inefficient?
   - ✓ / ✗

3. **RoPE mechanism:** Explain RoPE's geometric idea in plain language. What does "rotating" the Q and K vectors achieve? What property does the resulting dot product have?
   - ✓ / ✗

4. **Why RoPE wins:** Name the three properties that make RoPE better than alternatives. No need to explain each — just name them.
   - ✓ / ✗

---

## S17 · Sliding Window Attention + KV Cache + GQA
*Section 10 in Lecture 2 notes*

**Before you open the notes — write from memory:**
> What is the complexity problem with full attention? How does sliding window attention keep long-range info through layers? What does the KV cache store and why?

**Self-Evaluation Questions:**

1. **Sliding window:** Why is full self-attention O(n²)? What does sliding window attention trade away for efficiency? Why doesn't it lose all long-range information?
   - ✓ / ✗

2. **KV Cache:** Walk through token generation steps 5 and 6. What does the KV cache save? What would you have to recompute without it?
   - ✓ / ✗

3. **GQA:** In standard multi-head attention, how many K and V matrices are stored? In GQA, how many? What is the trade-off?
   - ✓ / ✗

4. **What breaks:** At inference time, you're generating a 100,000-token document. What resource becomes the bottleneck? Name the specific component.
   - ✓ / ✗

---

## S18 · Normalization + Next Word Prediction + Temperature
*Sections 11–13 in Lecture 2 notes*

**Before you open the notes — write from memory:**
> What is Pre-Norm and why is it better than Post-Norm? What is RMS-Norm? Name the three decoding strategies and what problem each addresses. Explain temperature mathematically and intuitively.

**Self-Evaluation Questions:**

1. **Pre-Norm:** Write out the Post-Norm and Pre-Norm formulas. What specific property of the residual connection does Pre-Norm preserve?
   - ✓ / ✗

2. **RMS-Norm vs Layer Norm:** What step does RMS-Norm skip? What does it trade away and what does it gain?
   - ✓ / ✗

3. **Decoding strategies:** Greedy → Beam Search → Sampling. For each: what does it do, what problem does it solve, and what problem does it leave unsolved?
   - ✓ / ✗

4. **Temperature:** T→0, T=1, T→∞. Describe the output distribution for each. Which would you use for: a code generator? a poem writer? a factual Q&A system?
   - ✓ / ✗

---

## S19 · Context Window + Prompting Techniques
*Sections 14–15 in Lecture 2 notes*

**Before you open the notes — write from memory:**
> What is "lost in the middle"? What is the difference between zero-shot, few-shot, and chain-of-thought prompting?

**Self-Evaluation Questions:**

1. **Context window:** Distinguish input tokens, output tokens, and context window. How do they relate to each other during generation?
   - ✓ / ✗

2. **Lost in the middle:** Describe this phenomenon and its practical implication for how you structure a long prompt.
   - ✓ / ✗

3. **Prompting ladder:** Zero-shot → Few-shot → Chain-of-Thought → Self-Consistency. For each, state: what you add to the prompt, what problem it solves, and when you would use it.
   - ✓ / ✗

4. **Application:** You're asking a model to review a 50-page contract and flag unusual clauses. Based on what you know about context windows and "lost in the middle," what practical strategy would you use?
   - ✓ / ✗

---

## S20 · Key Takeaways — Lecture 2 Synthesis
*Section 16 in Lecture 2 notes*

**No reading first. Close everything and fill this pipeline from memory:**
```
Transformer (2017)
  ↓ Encoder-only → [name + use case]
  ↓ Decoder-only → [name + use case]
  ↓ [winner for general LLMs] because [reason]
  ↓ Scale up: [what two things make it better?]
  ↓ MoE: [what problem does it solve?]
  ↓ Modern tweaks: [name 5]
  ↓ Control output with: [name 2 mechanisms]
  ↓ Steer without retraining: [name 3 techniques]
```

**Self-Evaluation Questions:**

1. **Modern LLM vs 2017 Transformer:** Complete the comparison table from memory (architecture, positional encoding, attention scope, K/V sharing, normalization, expert routing).
   - ✓ / ✗

2. **Explain to a colleague:** How would you explain to a software engineer colleague why LLMs got so much better between 2017 and 2026 — without saying "more data and more compute"?
   - ✓ / ✗

3. **Connect to Lecture 1:** Which Lecture 2 concept most directly fixes a limitation you identified in Lecture 1? Explain the connection.
   - ✓ / ✗

---

---

# PHASE 1 — LECTURE 3: LLM TRAINING

*Source: `CME295_1.md` → Lecture 3 sections*

---

## S21 · Two-Phase Pipeline + Pre-Training Objective
*Sections 1–2 in Lecture 3 notes*

**Before you open the notes — write from memory:**
> What are the two training phases? What is the training objective in Phase 1? What loss function is used and what does it measure?

**Self-Evaluation Questions:**

1. **Two phases:** Describe each phase in one sentence: goal, method, duration, output. Use the education analogy.
   - ✓ / ✗

2. **Why next-token prediction works:** How does predicting the next word force a model to learn geography, Python syntax, and human emotion simultaneously?
   - ✓ / ✗

3. **Cross-entropy loss:** `Loss = -log P(correct next token)`. What does this formula mean in plain words? What is the loss of a random model on a 50,000-token vocabulary?
   - ✓ / ✗

4. **Self-supervised:** Why is causal language modeling "self-supervised"? What does it mean that the labels "come from the data itself"?
   - ✓ / ✗

---

## S22 · Training Data
*Section 3 in Lecture 3 notes*

**Before you open the notes — write from memory:**
> Name the main training data sources. What five steps are in the data quality pipeline? Why is deduplication especially important?

**Self-Evaluation Questions:**

1. **Scale:** How many tokens does a modern pre-training corpus contain? How does that compare to English Wikipedia?
   - ✓ / ✗

2. **Data sources:** Name five training data sources. For each, say what skill it most likely contributes to the model.
   - ✓ / ✗

3. **Quality pipeline:** Name the five filtering steps in order. Why is each one necessary?
   - ✓ / ✗

4. **Deduplication:** Why does a document that appears 100 times in training cause the model to memorize it rather than learn from it? What does that imply about the training signal?
   - ✓ / ✗

---

## S23 · Training Infrastructure + Distributed Training
*Sections 4–5 in Lecture 3 notes*

**Before you open the notes — write from memory:**
> Why can't a large model train on one GPU? Name the four parallelism strategies. What is the pipeline bubble?

**Self-Evaluation Questions:**

1. **Why distribute:** Name three reasons a single GPU cannot train a 70B parameter model.
   - ✓ / ✗

2. **Four strategies:** For each of Data Parallelism, Tensor Parallelism, Pipeline Parallelism, and ZeRO: what is split, what is the main advantage, and what is the main limitation?
   - ✓ / ✗

3. **Pipeline bubble:** Describe the pipeline bubble. What fix reduces it? Why isn't it eliminated entirely?
   - ✓ / ✗

4. **ZeRO stages:** What is sharded at each of the three ZeRO stages? What is the approximate memory saving at Stage 3?
   - ✓ / ✗

5. **3D parallelism:** Describe which parallelism strategy maps to which dimension (outer/middle/inner). Why is tensor parallelism placed in the "within-machine" dimension specifically?
   - ✓ / ✗

---

## S24 · Numerical Precision
*Section 6 in Lecture 3 notes*

**Before you open the notes — write from memory:**
> What is the difference between FP32, FP16, and BF16? Why does BF16 beat FP16 for training? What is mixed precision training?

**Self-Evaluation Questions:**

1. **Why precision matters:** Why does storing a parameter in 16 bits instead of 32 bits matter at the scale of a 70B parameter model?
   - ✓ / ✗

2. **FP16 vs BF16:** Both are 16-bit. BF16 won. What specific property of FP16 makes it dangerous for training, and why doesn't BF16 have this problem?
   - ✓ / ✗

3. **Mixed precision:** Which parts of training use BF16 and which use FP32? Why can't optimizer states also use BF16?
   - ✓ / ✗

4. **The analogy:** BF16 is like writing measurements in meters with 2 decimal places. Explain in your own words what this analogy captures about the precision/range tradeoff.
   - ✓ / ✗

---

## S25 · Memory Optimization Tricks
*Section 7 in Lecture 3 notes*

**Before you open the notes — write from memory:**
> What is gradient checkpointing and what does it trade? What is gradient accumulation and when do you need it? What problem does Flash Attention solve?

**Self-Evaluation Questions:**

1. **Gradient checkpointing:** What are activations and why do they consume so much memory? What does gradient checkpointing do with them? What is the compute cost?
   - ✓ / ✗

2. **Gradient accumulation:** You want to train with effective batch size 1024 but only 128 fit in GPU memory. Walk through the micro-batch accumulation process step by step.
   - ✓ / ✗

3. **Flash Attention:** Standard attention stores an N×N matrix. What does Flash Attention do instead? What is the memory complexity change?
   - ✓ / ✗

4. **Connect:** These three tricks (checkpointing, accumulation, Flash Attention) each target a different memory bottleneck. For each, name the specific thing it reduces.
   - ✓ / ✗

---

## S26 · The Optimizer
*Section 8 in Lecture 3 notes*

**Before you open the notes — write from memory:**
> What is the Adam update rule? What do the first and second moments track? What bug does AdamW fix? What does the learning rate schedule look like?

**Self-Evaluation Questions:**

1. **Gradient descent:** Write the basic weight update rule. What does the learning rate control? What goes wrong if it's too high? Too low?
   - ✓ / ✗

2. **Adam:** Explain the two moment estimates (m and v) and what each one does to the update. Why is per-parameter learning rate adaptation useful?
   - ✓ / ✗

3. **AdamW bug fix:** What is weight decay? What bug does standard Adam have when you add it? How does AdamW fix it?
   - ✓ / ✗

4. **LR schedule:** Sketch the learning rate curve over training. What happens during warmup and why? What happens during cosine decay and why?
   - ✓ / ✗

5. **Gradient clipping:** What problem does it prevent? What specific thing does it cap?
   - ✓ / ✗

---

## S27 · Post-Training + SFT
*Sections 9–10 in Lecture 3 notes*

**Before you open the notes — write from memory:**
> Why can't a base model answer questions helpfully? What is SFT? What format does SFT data use? What is the key finding about data quality vs. quantity?

**Self-Evaluation Questions:**

1. **Base model failure mode:** Why would a base model, when asked "What is the capital of France?", continue with more questions instead of answering? What specifically causes this?
   - ✓ / ✗

2. **SFT mechanics:** What is in an SFT dataset? Which tokens contribute to the loss during training and which are masked? Why mask the instructions?
   - ✓ / ✗

3. **Chat template:** Write a sample chat template with system/user/assistant tokens for a simple Q&A. What does the model learn from this format?
   - ✓ / ✗

4. **Quality vs. quantity:** The Alpaca result showed 52,000 high-quality examples produced surprisingly capable behavior. Why does data quality matter more than scale at the SFT stage?
   - ✓ / ✗

---

## S28 · RLHF
*Section 11 in Lecture 3 notes*

**Before you open the notes — write from memory:**
> What problem does RLHF solve that SFT leaves open? What are the three steps of RLHF? What is the KL penalty and why is it needed?

**Self-Evaluation Questions:**

1. **Why SFT isn't enough:** Name two specific failure modes that remain after SFT. Why is "human preference" hard to encode as a simple loss function?
   - ✓ / ✗

2. **Three steps:** Describe each RLHF step in sequence: what data is collected, what model is trained, and what the output is.
   - ✓ / ✗

3. **Reward model:** What is the reward model? What is it initialized from? What does its output represent?
   - ✓ / ✗

4. **Reward hacking + KL penalty:** What is reward hacking? Walk through a concrete example of how the model could "game" the reward model. How does the KL penalty prevent this?
   - ✓ / ✗

---

## S29 · DPO + LoRA / QLoRA
*Sections 12–13 in Lecture 3 notes*

**Before you open the notes — write from memory:**
> What is DPO's core insight? How does it train without a reward model? What is LoRA's mathematical idea? What does QLoRA add?

**Self-Evaluation Questions:**

1. **DPO insight:** What mathematical relationship does DPO exploit? In plain words: what does it train the model to do with (chosen, rejected) pairs?
   - ✓ / ✗

2. **RLHF vs DPO:** Complete from memory:
   | | RLHF | DPO |
   |---|---|---|
   | Reward model needed? | | |
   | RL algorithm | | |
   | Stability | | |
   - ✓ / ✗

3. **LoRA math:** `ΔW = A × B`. What are the dimensions of A and B for a 4096×4096 weight matrix with rank r=8? How many parameters are in ΔW vs in A and B together?
   - ✓ / ✗

4. **QLoRA:** What two techniques does QLoRA combine? What memory reduction does it achieve for a 70B model (from ~280 GB to ~?)?
   - ✓ / ✗

5. **Adapter merging:** After LoRA fine-tuning, how do you deploy the model without added inference overhead?
   - ✓ / ✗

---

## S30 · Evaluation + Key Takeaways (Synthesis)
*Sections 14–15 in Lecture 3 notes*

**No reading first. Close everything and fill this pipeline from memory:**
```
Raw text corpus
  ↓ [step 1]
  ↓ [step 2]
  ↓ Pre-Training: [objective + hardware + key tricks]
  ↓ Base Model → describe it in one sentence
  ↓ [step name]: [what it does]
  ↓ [step name]: [what it does]
  ↓ Assistant Model → describe it in one sentence
```

**Self-Evaluation Questions:**

1. **Perplexity:** Define perplexity in plain words. What is the formula? What does a perplexity of 10 mean practically?
   - ✓ / ✗

2. **Benchmark contamination:** What is it? Why does it make a model look better than it is? How do you detect or avoid it?
   - ✓ / ✗

3. **LLM-as-a-judge:** What is the idea? What is the main limitation?
   - ✓ / ✗

4. **Full synthesis:** Name every engineering choice listed in the "Standard choice (2026)" table (precision, optimizer, LR schedule, parallelism, memory saving, post-training, fine-tuning efficiency). No looking.
   - ✓ / ✗

5. **Explain to your team:** You're presenting to colleagues. How do you explain in 2 minutes why training an LLM is not just "run gradient descent and wait"? What are the three most important engineering decisions?
   - ✓ / ✗

---

---

# PHASE 2 — LECTURES 4–8: NEW LEARNING

*For each lecture: watch one concept unit (~5–10 min), reconstruct, find the gap, evaluate.*  
*After completing each lecture, ask Claude to generate detailed notes (like `CME295_1.md`) for that lecture.*

---

## Lecture 4: Reinforcement Learning with LLMs (Sessions S31–S40)

**Expected topics:** reward modeling, PPO in depth, GRPO, Constitutional AI, process reward models, RLAIF, test-time compute scaling.

**How to identify concept units:** pause the video when the slide heading changes or the presenter says "so now let's talk about..."

**Generic self-evaluation questions for each session:**
1. Close the video. Explain the concept you just watched in plain language.
2. How does this concept connect to something from Lecture 3 (RLHF, DPO, SFT)?
3. What problem is this technique solving? What was insufficient before it?
4. What would happen if this technique was applied incorrectly or skipped?

**Session log (fill in as you go):**
| Session | Concept unit studied | ✓ / ✗ |
|---------|---------------------|--------|
| S31 | | |
| S32 | | |
| S33 | | |
| S34 | | |
| S35 | | |
| S36 | | |
| S37 | | |
| S38 | | |
| S39 | | |
| S40 · Synthesis | Full lecture synthesis | |

---

## Lecture 5: LLM Systems (Sessions S41–S50)

**Expected topics:** inference serving, batching, quantization (INT4/INT8), speculative decoding, continuous batching, memory management, serving frameworks (vLLM, TensorRT), latency vs. throughput.

**Generic self-evaluation questions for each session:**
1. Close the video. Explain the system optimization you just learned.
2. What specific bottleneck (compute, memory, latency, throughput) does this address?
3. What trade-off does it introduce?
4. If you were deploying a production LLM API, when would you apply this technique?

**Session log:**
| Session | Concept unit studied | ✓ / ✗ |
|---------|---------------------|--------|
| S41 | | |
| S42 | | |
| S43 | | |
| S44 | | |
| S45 | | |
| S46 | | |
| S47 | | |
| S48 | | |
| S49 | | |
| S50 · Synthesis | Full lecture synthesis | |

---

## Lecture 6: AI Agents (Sessions S51–S60)

**Expected topics:** tool use, function calling, ReAct framework, planning and decomposition, memory (short/long-term), multi-agent systems, failure modes, safety.

**Generic self-evaluation questions for each session:**
1. Close the video. Explain the agent capability or framework you just learned.
2. What can an agent do that a plain LLM cannot?
3. What failure mode does this concept address or introduce?
4. Describe a concrete workflow in your own work that this agent capability could automate.

**Session log:**
| Session | Concept unit studied | ✓ / ✗ |
|---------|---------------------|--------|
| S51 | | |
| S52 | | |
| S53 | | |
| S54 | | |
| S55 | | |
| S56 | | |
| S57 | | |
| S58 | | |
| S59 | | |
| S60 · Synthesis | Full lecture synthesis | |

---

## Lecture 7: LLM Evaluation (Sessions S61–S68)

**Expected topics:** benchmark design, HELM, LMSYS arena, red-teaming, safety evaluation, hallucination measurement, robustness, human evaluation at scale.

**Generic self-evaluation questions for each session:**
1. Close the video. What evaluation method did you just study? What does it measure?
2. What can this method NOT measure? Where does it fail?
3. How could a model game this evaluation without actually improving?
4. How does this evaluation method complement the ones you already know (perplexity, benchmark contamination)?

**Session log:**
| Session | Concept unit studied | ✓ / ✗ |
|---------|---------------------|--------|
| S61 | | |
| S62 | | |
| S63 | | |
| S64 | | |
| S65 | | |
| S66 | | |
| S67 | | |
| S68 · Synthesis | Full lecture synthesis | |

---

## Lecture 8: Diffusion LLMs (Sessions S69–S76)

**Expected topics:** diffusion processes (forward/reverse), score matching, masked diffusion for discrete tokens, comparison to autoregressive generation, current state of the field.

**Generic self-evaluation questions for each session:**
1. Close the video. Explain the diffusion concept you just watched in plain language.
2. How does diffusion-based generation differ from autoregressive token-by-token generation?
3. What advantage does diffusion offer? What problem does it still face?
4. Connect this to something you know from earlier in the course (tokenization, attention, training objectives).

**Session log:**
| Session | Concept unit studied | ✓ / ✗ |
|---------|---------------------|--------|
| S69 | | |
| S70 | | |
| S71 | | |
| S72 | | |
| S73 | | |
| S74 | | |
| S75 | | |
| S76 · Synthesis | Full course synthesis | |

---

---

## Final Synthesis Session (after S76)

**No notes. No video. Close everything.**

Answer these from memory:

1. Draw the architecture of a modern LLM (decoder-only) and label every component.
2. Describe the full training pipeline from raw text to deployed assistant in 10 steps.
3. Name and explain the five most important engineering improvements made to the original 2017 Transformer.
4. Explain to a non-technical executive why fine-tuning a base model for a specific business task is feasible and affordable.
5. What is the most surprising thing you learned in this course? Can you explain why it surprised you?

---

*Schedule built for Stanford CME295 — Transformers & LLMs (Autumn 2026)*  
*Learning protocol based on retrieval practice (Roediger & Karpicke, 2006) and desirable difficulties (Bjork, 1994).*
