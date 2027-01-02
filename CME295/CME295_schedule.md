# CME295 — 30-Minute Daily Learning Schedule

> **Program:** 80 sessions · 5 days/week · ~16 weeks to completion  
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
| S10a | 2026-12-26 09:47 | 33 min | 36 min (video 20, card 1, recap 8, questions 7) | Cross-attention: Q comes from the decoder, K and V from the encoder (answered the other way around) |
| S11 | 2026-12-26 11:56 | 16 min | 10 min (items not timed separately; reading instead of the video) | Text-to-text: the task must be written in the input text, or GPT doesn't know what to answer |
| S12 | 2026-12-26 12:07 | 15 min | 16 min (reading 8, questions 8) | None |
| S13 | 2026-12-26 12:38 | 32 min | not finished, continued 2026-12-27; restarted (first start 12:31, learner got lost; reading in small parts instead of the video) | |
| S13 | 2026-12-27 14:58 | 32 min | not finished, continued 2026-12-29 (reading in 2 small parts + card, questions after) | |
| S13 | 2026-12-29 16:33 | 32 min | 106 min on the clock, break not confirmed (reading, card and improving the card 95, of which a 55 min gap 16:53–17:48; recap + questions 11) | Text-to-text: the single form is "continue this text" |
| S14 | 2026-12-29 18:33 | 20 min | 8 min (questions 3, reading 5; questions first, summary in the chat, no recap) | None |
| S15a | 2026-12-29 18:41 | 21 min | 28 min (items not timed separately; reading in the chat, 4 questions, no recap) | None |
| S15b | 2026-12-29 19:09 | 20 min | 15 min (items not timed separately; reading in the chat, 4 questions, no recap) | Small: load balancing wants equal use on average over many tokens, not equal scores for each token |
| S16a | 2026-12-29 19:56 | 22 min | 37 min (items not timed separately; reading in the chat, 4 questions, no recap) | ALiBi and T5 bias change the scores, not q and k; the ALiBi bias is negative |
| S16b | 2026-12-30 11:13 | 25 min | 31 min, without 20 min of breaks (reading and card 26, recap + questions 5) | None |
| S17a | 2026-12-30 12:28 | 21 min | 13 min (items not timed separately; reading in the chat, 4 questions, no recap) | Small: q isn't cached because no later token uses it, not because of how it is computed |
| S17b | 2026-12-31 00:03 | 28 min | 41 min on the clock, break not confirmed (reading and card 32, recap + questions 9) | None |
| S18a | 2026-12-31 10:40 | 21 min | 47 min on the clock in three parts, pauses between them left out (reading and card 23, break not confirmed; recap + questions 24) | Order of Norm and Attention in pre-norm |
| S18b | 2026-12-31 11:54 | 31 min | 33 min (chat about the plan 3, recap 7, video 17, questions 6) | None |
| S19 | 2026-12-31 12:40 | 23 min | 6 min (recap and reading 3, questions 3) | RoPE rotates q and k, not k and v (recap question) |
| S20a | 2027-01-01 12:38 | 16 min | 6 min (items not timed separately; 4 questions, no video: its transcript has no new topics) | None |
| S20b | 2027-01-01 12:46 | 16 min | 11 min (items not timed separately; 4 questions, no video: its transcript has no new topics) | RoPE rotates q and k, not k and v (second time) |
| S21 | 2027-01-01 13:24 | 24 min | 19 min (items not timed separately; reading in the chat instead of the video, 2 recap + 4 questions) | Small: with the causal mask, a token also attends to itself (recap question) |
| S22 | 2027-01-01 15:37 | 20 min | 8 min (items not timed separately; reading in the chat instead of the video, 2 recap + 4 questions) | None |
| S24 | 2027-01-01 15:47 | 21 min | recap + questions 6 min, on 2027-01-02 from 12:46; the reading (in the chat, before the overnight break) was not timed | None |
| S25 | 2027-01-02 13:16 | 23 min | 20 min on the clock (items not timed separately; reading in the chat instead of the video, 2 recap + 4 questions) | None |
| S26 | 2027-01-02 22:56 | 23 min | 27 min on the clock (items not timed separately; reading in the chat instead of the video, 2 recap + 4 questions) | Bradley-Terry: equal scores give sigmoid(0) = 0.5 (mixed up with the −log of the loss); the scores come from the reward model, not from the person |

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
- [X] S10 · End-to-End Example + Key Takeaways (Synthesis)

### Phase 1 — Lecture 2: Large Language Models
- [X] S11 · Recap + Transformer Variants
- [X] S12 · BERT
- [X] S13 · GPT + Encoder-Decoder vs Decoder-Only ★
- [X] S14 · Scaling Laws + What is an LLM
- [X] S15 · Mixture of Experts ★
- [X] S16 · RoPE & Modern Positional Embeddings ★
- [X] S17 · Sliding Window Attention + KV Cache + GQA ★
- [X] S18 · Normalization (Pre-Norm, RMS-Norm) + Next Word Prediction + Temperature ★
- Optional project 1 · Build a small GPT (after S18, not counted)
- [X] S19 · Context Window + Prompting Techniques
- [X] S20 · Key Takeaways (Synthesis)

### Phase 1 — Lecture 3: LLM Training
- [X] S21 · The Two-Phase Pipeline + Pre-Training Objective
- [X] S22 · Training Data
- [X] S24 · Mid-Training + Long-Context Training (YaRN)
- [X] S25 · Supervised Fine-Tuning (SFT) + LoRA
- [X] S26 · Preference Tuning + Reward Model
- [ ] S27 · RLHF + DPO
- [ ] S28 · Reasoning Models
- [ ] S29 · GRPO + On-Policy Distillation (overview)
- [ ] S30 · Evaluation + Key Takeaways (Synthesis)
- Optional project 2 · Reproduce GPT-2 (after S30, not counted)

### Phase 2 — Lecture 4: Reinforcement Learning with LLMs
- [ ] S31–S40 · (10 sessions, ~5–8 min per concept unit)

### Phase 2 — Lecture 5: LLM Systems
- [ ] S41–S44 · (4 sessions)
- [ ] S23 · Training Infrastructure + Distributed Training Strategies
- [ ] S45–S50 · (6 sessions)

### Phase 2 — Lecture 6: AI Agents
- [ ] S51–S60 · (10 sessions)

### Phase 2 — Lecture 7: LLM Evaluation
- [ ] S61–S68 · (8 sessions)

### Phase 2 — Lecture 8: Diffusion LLMs
- [ ] S69–S76 · (8 sessions)

### Phase 3 — Lecture 9: Trending Topics + End of Course
- [ ] S77 · Multimodality (images as tokens)
- [ ] S78 · Decision Models + Looped Transformers + Other Directions
- [ ] S79 · Final Questionnaire, Lectures 1–4
- [ ] S80 · Final Questionnaire, Lectures 5–8 + Next Steps

---

## Topics to explore in depth (from the 2026 transcripts, 2026-12-24)

Chosen after reading the transcripts of all 9 lectures (`videos/transcripts/L1–L9.txt`, local only).
They are the **first reference** for what the lectures say; `CME295_1.md` comes second, because it
also has material that isn't in the 2026 videos. Rule for choosing: essential to a modern
Transformer, **and** too brief in the video. Everything else stays light.

### A. Core architecture: go deep

| When | Topic | Lecture | What the video leaves out | How |
| --- | --- | --- | --- | --- |
| S10 | Layer normalization | L1 1:23:55 | What it computes | Card ready: `deep-dives/layer-norm.md` |
| S13 ★ | The feed-forward layer, and where the parameters are | L1 1:17:45, 1:36:20, 1:40:50 | It says most parameters are here, without counting them. Activation functions aren't named (modern models use SwiGLU) | Card ready: `deep-dives/gpt-decoder-block.md` |
| S15 ★ | MoE routing and load balancing | L2 0:36:03–0:42:30 | Little: routing collapse, the extra loss and shared experts are all explained | Questions only, no card (the video is already 17 min) |
| S16 ★ | RoPE | L2 1:01:58–1:09:28 | The key step, that q·k depends only on the distance between positions, is skipped (1:07:11); more than 2 dimensions in one sentence | Card ready: `deep-dives/rope.md`. 24 min of video: split into S16a (position embeddings) and S16b (RoPE + card) |
| S17 ★ | KV cache size, then GQA and MLA | L2 1:13:15–1:18:13; L5 1:22:49–1:24:30; L5 1:28:01–1:32:40 | How big the cache gets. GQA's saving is given (91% with 2 groups for 24 heads), not the gigabytes | Card ready: `deep-dives/kv-cache-size.md` |
| S18 ★ | Pre-norm and RMSNorm | L2 1:18:13–1:21:09 | 3 min for both, no numbers | Card ready: `deep-dives/layer-norm.md` (RMSNorm part added) |

### B. Later lectures: worth more than the light treatment

In order of importance for the goal. No cards for now: use the video and the questions.

| Lecture | Topic | Minutes | Why |
| --- | --- | --- | --- |
| L5 | Flash attention: compute the softmax piece by piece, so the N×N matrix is never stored | 0:09:12–0:50:48 | Same result, less memory traffic. Split into 3 sessions |
| L5 | Memory-bound or compute-bound (roofline) | 1:15:50–1:22:49 | Explains why decoding is slow, so why KV cache, GQA and speculative decoding exist |
| L5 | Speculative decoding | 1:32:40–1:45:27 | Idea and accept/reject rule; skip the proof (1:36–1:44) |
| L3 (S24) | Long-context training and YaRN | 0:23:41–0:31:47 | Follows directly from RoPE |
| L4 | Policy gradient → advantage → clipping → GRPO | 0:12:23–1:22:41 | How reasoning models are trained. Learn the chain of reasons, not the formulas |
| L4 | On-policy distillation | 1:25:17–1:43:26 | New in 2026, used by recent open models |
| L8 | Masked diffusion: masking, remasking, speed | 0:38:23–0:48:55, 1:22:39–1:42:38 | The main alternative to one token at a time |
| L6 | Tool calling in 3 steps, and the ReAct loop | 0:44:31–1:02:30, 1:24:26–1:29:02 | The basis of every agent |
| L7 | LLM-as-a-judge and its biases; pass@k | 0:33:48–0:53:34, 0:17:14–0:28:55 | The evaluation tools most useful in practice |
| L9 | Images as tokens (ViT); looped Transformers | 0:37:35–0:49:00, 1:06:08–1:07:54 | The same Transformer beyond text (S77, S78) |

### C. Keep light or skip

- Skip: the ELBO and loss derivations (L8 1:01:37–1:22:39), the speculative decoding proof, the
  sine/cosine derivation (L2 0:50–0:56), BLEU and METEOR (L7 0:28:55–0:33:48).
- **Not in the 2026 videos**, only in the notes: numerical precision, gradient checkpointing and
  accumulation, the optimizer, QLoRA and adapter merging (all moved to "Optional: training
  mechanics", after S30), the deduplication and filtering steps (S22), perplexity (S30).

### Decisions (learner, 2026-12-25)

- **Follow the 2026 videos.** S24–S29 now follow Lecture 3 in order (0:22:18–1:27:47), including
  the two parts no session covered. The old S24–S26 (precision, memory tricks, optimizer) had no
  video of their own; flash attention stays in Lecture 5.
- **S23 in Lecture 5** (learner, 2027-01-01): distributed training is in the Lecture 5 video, so S23 is
  done after S44. It keeps its number.
- **Lecture recaps:** each synthesis session ends with that lecture's part of the L9 recap,
  watched after recalling from memory (times are at each synthesis session).
- **End of course:** a questionnaire on everything, a way to keep up with papers, a small project.

### Transcript check

Complete: every lecture runs to the end, the times are in order, and three clips transcribed again
matched. Made by a small speech model, so technical words are often wrong. Formulas are unreliable:
check them on the slide.

| Written | Means | Written | Means |
| --- | --- | --- | --- |
| laws, last function | loss, loss function | HPM, S-TRAM, S run | HBM, SRAM |
| Laura | LoRA | reach point | ridge point |
| RUP, alibi | RoPE, ALiBi | atom optimizer | Adam |
| fit for a / feed for neural network | feed-forward network | page detention | paged attention |
| mass self-attention, mass token | masked self-attention, mask token | elbow | ELBO |
| context route | context rot | by-encoder | bi-encoder |
| DAPL | DAPO | Wort to Vec, for to veg | Word2vec |

Two places to watch: at L2 1:16 the first "group query attention" is **multi-query** attention (the
slide says MQA, 1 group); at L5 1:42:45 "t of x minus t of x" is t(x) − d(x).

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
> **Done as S10a only** (example + layer norm card). The synthesis below and the recap of Lecture 1 moved to S20a (2026-12-26).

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

**S10a (2026-12-26), end-to-end example and layer norm card:**

- **Recap 1** causal mask: why copying is impossible at inference ✓ (the next token doesn't exist yet). Flag closed.
- **Recap 2** cross-attention, source of Q, K, V ✗: answered Q from the encoder, K and V from the decoder. Correct: Q = decoder vector · W_Q; K and V = encoder output · W_K, W_V. Flag re-tested once, so removed.
- **Bad question:** "x → (1), encoder output → (2), (1) and (2) → (3), fill in the blanks" → "which source, decoder or encoder, does each of Q, K and V come from?" (three things asked at once). First version not scored.
- **Q1** final softmax: one probability per token of the vocabulary ✓
- **Q2** layer norm of [1, 2, 3] and [5, 10, 15] gives the same output ✓ (first scored ½ for a missing "because"; corrected, see `question_guidelines.md` rule 7).
- **Chain ✓** decoder vector → linear → softmax → choose a token → add it to the decoder input.

**Gate: Advance.** Chain ✓. S10b (recall of Lecture 1 + L9 recap) moved to S20a on 2026-12-26: the learner found a recap right after the lecture too early. The synthesis questions above belong to S20a.

**Next up (S11), Transformer variants:**

- **Video:** Lecture 2, 0:00:00–0:04:47, "Introduction" (5 min).
- **Notes:** `CME295_1.md`, Lecture 2 §2 Transformer Variants.
- **Extra (optional), for today's gap:** Jay Alammar, *The Illustrated Transformer*, the part on encoder-decoder attention.
- **Prime question:** if you remove the encoder from the Transformer, which decoder sublayer has nothing left to read? Answer: its name.

---

---

# PHASE 1 — LECTURE 2: LARGE LANGUAGE MODELS

*Source: `CME295_1.md` → Lecture 2 sections*

---

## S11 · Recap + Transformer Variants
*Sections 1–2 in Lecture 2 notes*

**Before you open the notes — write from memory:**
> What happens when you remove the encoder from a Transformer? What happens when you remove the decoder?

**Self-Evaluation Questions:**

*(The recap of Lecture 1 moved to S20a.)*

1. **Encoder-only:** If you remove the decoder, what does the remaining model do well? What can it no longer do?
   - ✓ / ✗

2. **Decoder-only:** If you remove the encoder (and cross-attention), what does the remaining model do? What does it lose?
   - ✓ / ✗

---

**S11 (2026-12-26), read in the chat instead of the video:**

- **Recap 1** the loop stops when the decoder produces `[EOS]` ✓
- **Recap 2** layer norm averages the 512 numbers of the one token ✓
- **Q1** "The bank of the river": in GPT "bank" can't read "river", because of the causal mask ✓
- **Chain ✗** input for sentiment with GPT: answered `[BOS] I love this phone [EOS][BOS]`, with no instruction. Correct: write the task in the text and end where the answer goes ("Is this tweet positive or negative? Tweet: … Answer:").

**Gate:** advance (light session, no repeat). One question on text-to-text added to S13 (core).

**Next up (S12), BERT:**

- **Video:** Lecture 2, 0:04:47–0:13:47, "BERT and encoder-only models" (9 min), or **notes** `CME295_1.md`, Lecture 2 §3.
- **Extra (optional), for today's gap:** `CME295_1.md`, Lecture 2 §4, "The Text-to-Text Idea".
- **Prime question:** BERT learns by guessing hidden words in a sentence. Who has to write the correct answers for that training? Answer: one short phrase.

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

**S12 (2026-12-26), read in the chat instead of the video; recap skipped (right after S11):**

- **Q1** the correct answers for the masked words come from the original sentence ✓
- **Q2** self-attention brings the sentence into the [CLS] vector ✓
- **Q3** pre-trained BERT already understands text before the first labeled email ✓
- **Chain ✓** step 1 pre-training, unlabeled; step 2 fine-tuning, labeled.

**Gate:** advance, no flags.

**Next up (S13 ★), GPT and decoder-only:**

- **Video:** Lecture 2, 0:13:47–0:19:23, "GPT and decoder-only models" and "Encoder-decoder versus decoder-only" (6 min), or **notes** `CME295_1.md`, Lecture 2 §4–5.
- **Deep dive:** `deep-dives/gpt-decoder-block.md` (5 min).
- **Extra (optional):** Jay Alammar, *The Illustrated GPT-2*.
- **Prime question:** the original encoder-decoder can also generate text. What does GPT no longer have to treat separately? Answer: one short phrase.

---

## S13 · GPT + Encoder-Decoder vs Decoder-Only
> 🔎 **Deep dive card:** `deep-dives/gpt-decoder-block.md` (5 min), read after the video. One of the session's questions is on the card.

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

**S13 (2026-12-29), read in the chat instead of the video, plus the card:**

- **Recap 1 (S11 flag, closed)** tweet classification: wrote the question and the tweet in the input ✓
- **Recap 2** BERT's [MASK] reads the whole sentence, both sides ✓
- **Q1** no cross-attention, because there is no encoder to read ✓
- **Q2** masked self-attention brings "cat" to the last position ✓
- **Q3** the FFN holds most of the block's parameters ✓
- **Q4** GPT learns to predict the next token ✓
- **Q5** "bank" can't read "river" in GPT: causal attention ✓
- **Q6 ½** the single form of all tasks: said the task goes in the input; missing "continue this text" (text-to-text).
- **Chain ✓** no encoder → the sentence goes in the input sequence with the task → causal self-attention reads it → translation.
- **Card:** the learner asked for the FFN diagrams, the SwiGLU explanation, and the FFN before the parameter count.

**Gate:** advance, no flags.

**Next up (S14), scaling laws and what an LLM is:**

- **Video:** Lecture 2, 0:19:23–0:29:05, "Scaling laws" to "Large Language Model definition" (10 min), or **notes** `CME295_1.md`, Lecture 2 §6–7.
- **Extra (optional), for today's gap:** `CME295_1.md`, Lecture 2 §4, "The Text-to-Text Idea".
- **Prime question:** you have a fixed amount of compute to train a model. If you make the model bigger, what must you reduce? Answer: one short phrase.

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

**S14 (2026-12-29), questions before the reading, as the learner asked; no recap (right after S13):**

- **Q1** same compute, bigger model → fewer training tokens ✓
- **Q2** 100B parameters on 500B tokens: undertrained (Chinchilla, 20 tokens per parameter) ✓
- **Q3** training cost is in FLOPs, not FLOP/s ✓
- **Chain ✓** fixed compute → bigger model → fewer tokens per parameter → undertrained → a smaller model can win.

**Gate:** advance, no flags.

**Next up (S15 ★), Mixture of Experts:**

- **Video:** Lecture 2, 0:29:05–0:45:36, "Mixture of experts (MoE)" to "Load balancing loss" (17 min), or **notes** `CME295_1.md`, Lecture 2 §8.
- **Extra (optional):** `deep-dives/gpt-decoder-block.md`, "Inside the FFN" (the part MoE replaces).
- **Prime question:** a block has 8 FFNs (experts) instead of 1, and each token uses only 2 of them. What must the model decide for each token? Answer: one short phrase.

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

**S15a (2026-12-29), how MoE works, read in the chat (0:29:05–0:36:03 of the video):**

- **Learner's own point:** MoE doesn't save memory, because all the experts are loaded ✓. Corrected: it saves compute per token in training too, not only in inference.
- **Q1** MoE replaces the FFN ✓
- **Q2** 8 → 16 experts, still 2 per token: compute per token stays the same, memory goes up ✓
- **Q3** the router gives 8 scores, one per expert; top 2, softmax, weighted ✓
- **Chain ✓** many experts → more parameters → each token uses a few → much lower compute.

**Gate:** advance to S15b, no flags. The tracker is ticked after S15b.

**Next up (S15b ★), routing collapse and load balancing:**

- **Video:** Lecture 2, 0:36:03–0:45:36, "Load balancing loss" (10 min), or **notes** `CME295_1.md`, Lecture 2 §8, from "The Routing Collapse Problem".
- **Prime question:** early in training, the router happens to send most tokens to expert 3. Only the experts that are used learn. What happens to expert 3's share of the tokens later? Answer: one short phrase.

---

**S15b (2026-12-29), routing collapse and load balancing, read in the chat:**

- **Q1** an expert not chosen in a step gets gradient 0 ✓
- **Q2** name of the problem: "expert collapse" ✓ (the notes say routing collapse)
- **Q3** the load-balancing loss penalizes sending too many tokens to the same expert ✓. Added: equal use on average, not equal scores for each token.
- **Chain ✓** chance → expert 3 is trained more → higher score → more tokens → collapse.
- **Unclear example, fixed in the chat:** the load-balancing table skipped the step share × probability; the learner noticed. Show every step of a calculation.

**Gate:** advance, no flags.

**Next up (S16a ★), position embeddings, from learned to ALiBi:**

- **Video:** Lecture 2, 0:45:36–1:01:58, "Position embeddings" (16 min), or **notes** `CME295_1.md`, Lecture 2 §9, up to and including "ALiBi".
- **Extra (optional):** `positional-encoding-explained.md`, to refresh the Lecture 1 version.
- **Prime question:** position information is needed when one token compares itself with another. Which sublayer of a block needs it? Answer: name the sublayer.
- **Then S16b:** RoPE, 1:01:58–1:09:28, with the card `deep-dives/rope.md`.

---

## S16 · RoPE & Modern Positional Embeddings
> 🔎 **Deep dive card for S16b:** `deep-dives/rope.md` (5 min), read after the video.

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

**S16a (2026-12-29), position embeddings up to ALiBi, read in the chat:**

- **Q1** learned embeddings: no position vector for position 5,000 ✓
- **Q2 ✗** what ALiBi adds its bias to: said the attention layer, then after a hint "Q and K". Correct: the scores, before the softmax.
- **Q3 ½** score 3.0, m = 0.5, distance 4: answered 5 (sign wrong), after a hint "-1". Correct: 3 − 2 = 1.
- **Chain ✓** far token → lower score → softmax → lower weight.

**Gate:** advance with flag (two atomic steps below ✓). Flag in S16b and S20. The tracker is ticked after S16b.

**Next up (S16b ★), RoPE:**

- **Video:** Lecture 2, 1:01:58–1:09:28, "Rotary position embeddings (RoPE)" (8 min), or **notes** `CME295_1.md`, Lecture 2 §9, "RoPE".
- **Deep dive:** `deep-dives/rope.md` (5 min).
- **Prime question:** two arrows are both turned by the same angle. What happens to the angle between them? Answer: one short phrase.

---

**S16b (2026-12-30), RoPE, read in the chat, plus the card:**

- **Recap 1 (S16a flag, closed)** ALiBi adds its bias to the scores ✓
- **Recap 2** 1 position back scores higher than 6 back ✓ (gave the formula, with the minus sign)
- **Q1** RoPE rotates q and k ✓
- **Q2** positions 5 and 3 → 105 and 103: same score, 0.50 ✓
- **Q3** position 4, θ = 30°: α = 120° ✓
- **Chain ✓** angle between the arrows changes by (m − n) × θ → the score depends on the distance.
- **Card:** the learner asked for the rotation matrix R.

**Gate:** advance, no flags.

**Next up (S17a ★), sliding window attention and the KV cache:**

- **Video:** Lecture 2, 1:09:28–1:13:15, "Sliding Window Attention (SWA)" (4 min), then Lecture 5, 1:22:49–1:24:30, "KV caching" (2 min), or **notes** `CME295_1.md`, Lecture 2 §10, up to "KV Cache" included.
- **Prime question:** GPT has generated 5 tokens and now generates the 6th. The k and v of the first 5 tokens were already computed. Do they change when the 6th token is added? Answer: yes / no.

---

## S17 · Sliding Window Attention + KV Cache + GQA
> 🔎 **Split into two sittings:** S17a = sliding window and KV cache; S17b = GQA and MLA (L5 1:28:01–1:32:40) with the cache size card. 🔎 **Card for S17b, ready:** `deep-dives/kv-cache-size.md` (5 min). See "Topics to explore in depth".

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

**S17a (2026-12-30), sliding window and KV cache, read in the chat:**

- **Q1** length × 3 → scores from 1 million to 9 million ✓ (gave the increase, 8 million more)
- **Bad question:** "By how many times does the number grow?" → "How many times as many scores are there?" (9 times as many, or 8 times more: both readings fit)
- **Q2** window of 2: A's information reaches E through C ✓
- **Q3** q isn't cached because only the current token uses it ✓. Corrected: k and v are kept because later tokens use them; all three come from the same token vector.
- **Chain ✓** causal mask → old k, v don't change → cache → less compute, more memory.

**Gate:** advance to S17b, no flags. The tracker is ticked after S17b.

**Next up (S17b ★), GQA and MLA:**

- **Video:** Lecture 2, 1:13:15–1:18:13, "Group Query Attention (GQA)" (5 min), then Lecture 5, 1:30:43–1:32:40, "Multi-head latent attention (MLA)" (2 min), or **notes** `CME295_1.md`, Lecture 2 §10, "Grouped Query Attention (GQA)".
- **Deep dive:** `deep-dives/kv-cache-size.md` (5 min).
- **Prime question:** to make the KV cache smaller, several heads could share some of their vectors. Which vectors are worth sharing? Answer: name them.

**S17b (2026-12-31), GQA and MLA, read in the chat, with the cache size card:**

- **Recap (S17a)** 6th token enters, 5 cached → new k and v for 1 token ✓
- **Q1** 32 heads, GQA with 4 groups → 4 k vectors per token, per block ✓
- **Q2** why GQA with 8 groups and not MQA: heads too similar, quality drops ✓
- **Q3** MLA stores one small vector; k and v are rebuilt with learned matrices ✓
- **Bad question:** "text gets longer → … → … → the heads share k and v, but each keeps its own q" → "(1) what happens to the KV cache? (2) which hardware resource runs short?" (it asked for the chain and for why q isn't shared)
- **Chain ✓** longer text → cache grows → memory runs short → GQA, fewer k and v stored.

**Gate:** advance to S18, no flags.

**Next up (S18a ★), pre-norm and RMSNorm:**

- **Video:** Lecture 2, 1:18:13–1:21:09, "Pre-Norm versus Post-Norm" and "LayerNorm versus RMSNorm" (3 min), or **notes** `CME295_1.md`, Lecture 2 §11.
- **Deep dive:** `deep-dives/layer-norm.md` (5 min), with the new RMSNorm part.
- **Extra (optional):** none, no gap found in S17b.
- **Prime question:** the original Transformer computes LayerNorm(x + Sublayer(x)). Modern models move the norm. Where would you put it, so that x passes through unchanged? Answer: a formula.

---

## S18 · Normalization + Next Word Prediction + Temperature
> 🔎 **Split into two sittings:** S18a = pre-norm and RMSNorm (L2 1:18:13–1:21:09); S18b = next token prediction and temperature (L2 1:21:09–1:35:22). 🔎 **Card for S18a, ready:** `deep-dives/layer-norm.md`, RMSNorm part added 2026-12-31. See "Topics to explore in depth".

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

**S18a (2026-12-31), pre-norm and RMSNorm, read in the chat, plus the card:**

- **Recap (S17)** 32 heads, GQA with 8 groups → 32 q vectors ✓
- **Q1 ✗** pre-norm formula: said x + Norm(Sublayer(x)) (½, x in the right place), then after a hint Norm(x + Sublayer(x)), which is post-norm. Correct: x + Sublayer(Norm(x)).
- **Q2** what flows back more easily along the residual path: the gradient ✓
- **Q3** RMSNorm doesn't subtract the mean ✓
- **Chain ✓** norm only on the sublayer's input → x unchanged → stable gradient → stable training.

**Gate:** advance to S18b, no flags (chain ✓, one atomic step below ✓). The formula is the S18b recap question. The tracker is ticked after S18b.

**Next up (S18b ★), next token prediction and temperature:**

- **Video:** Lecture 2, 1:21:09–1:35:22, "Next token prediction" (14 min), or **notes** `CME295_1.md`, Lecture 2 §12 and §13.
- **Deep dive:** none.
- **Extra (optional, for the formula):** the pre-norm part of `deep-dives/layer-norm.md`, 1 min.
- **Prime question:** the model gives "bear" 60%, "dog" 30% and "car" 10% as the next token. If it always picks the most likely token, and you send the same prompt twice, are the two answers the same or different? Answer: one word.

---

**S18b (2026-12-31), next token prediction and temperature, video watched:**

- **Recap 1 (S18a)** pre-norm formula: x + Sublayer(Norm(x)) ✓ (missed in S18a, now right)
- **Recap 2 (S15)** MoE replaces the FFN ✓
- **Q1** greedy decoding, same prompt twice → bear, bear ✓
- **Bad question:** "Is the token the same as the first, or a different one? Answer: one word." → "Which token does it choose the first time, and which the second time?" (the answer "no" fitted both readings)
- **Q2** top-p with p = 0.7 → bear and dog ✓, with the reason
- **Q3** T from 1 to 0.5 → probability of the top token goes up ✓
- **Q4** T extremely large, 4 tokens → 25% each ✓
- **Chain ✓** T near 0 → score differences grow → top token's probability grows → almost the same answer every time.

**Gate:** advance to S19, no flags. All 6 core topics are done.

**Next up (S19), context window and prompting:**

- **Video:** Lecture 2, 1:35:22–1:43:14, "Prompting", "Context rot" and "Chain of Thought (CoT)" (8 min), or **notes** `CME295_1.md`, Lecture 2 §14 and §15.
- **Deep dive:** none. **Extra (optional):** none, no gap found in S18b.
- **Optional project 1** can start any time from now.
- **Prime question:** a model has a context window of 1,000 tokens, and your prompt takes 900. How many tokens can it generate before the window is full? Answer: a number.

---

## Optional project 1 · Build a small GPT (after S18)

*Added 2026-12-26, agreed with the learner. Not a session, not counted in the tracker, and it doesn't
block S19: offer it once S18 is done.*

- **Why:** the course explains how training works but has no coding.
- **Follow:** Andrej Karpathy, [Let's build GPT: from scratch, in code, spelled out](https://www.youtube.com/watch?v=kCc8FmEb1nY)
  (about 2 hours). Split it into several sittings.
- **Result:** a tiny GPT in Python (PyTorch), trained to write text in the style of Shakespeare.
- **Check at the end:** point to the causal mask, the feed-forward layer, the residual connections and
  layer norm in your own code.
- **Differs from Llama:** it uses learned position embeddings, not RoPE, and ReLU, not SwiGLU.
- **BERT:** don't train one from scratch; fine-tuning a pre-trained one is more useful.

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

**S19 (2026-12-31), context window and prompting:**

- **Recap 1 (S16) ✗** which vectors RoPE rotates: said k and v. Correct: q and k, because together they make the score.
- **Recap 2 (S18b)** same grade every time → T close to 0 ✓
- **Q1** window 1,000, prompt 900 → 100 tokens left ✓
- **Q2** text 10 times longer → chance of finding the fact goes down ✓
- **Q3** three labelled examples in the prompt → few-shot ✓
- **Chain ✓** one problem → several responses → vote → more reliable answer.

**Gate:** advance to S20a, with one ⚠️ flag in S20b (RoPE, core topic).

**Next up (S20a), Lecture 1 synthesis:**

- **First:** nothing to read. Recall the translation Transformer from memory.
- **Video (after the recall):** Lecture 9, 0:00:59–0:05:38, Lecture 1 recap (5 min), or **notes** `CME295_1.md`, Lecture 1 §16.
- **Extra (optional, for the RoPE gap):** `deep-dives/rope.md`, 5 min.
- **Prime question:** in the decoder's cross-attention, which of q, k and v is computed from the decoder's own vectors? Answer: one letter.

---

## S20 · Key Takeaways — Lecture 2 Synthesis
> **Two sittings** (2026-12-26). **S20a = Lecture 1:** recall the S10 pipeline from memory, watch the recap L9 0:00:59–0:05:38 (5 min), then up to 4 of the S10 synthesis questions, one on where Q, K and V come from in cross-attention (missed in S10a). Lecture 1's questionnaire questions are already written. **S20b = Lecture 2**, below.
>
> 🔁 **S20b, at the end, after recalling from memory:** watch the recap of Lecture 2, L9 0:05:38–0:13:18 (8 min), then write that lecture's 5 questions in `questionnaire.md`.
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

**S20a (2027-01-01), Lecture 1 synthesis:**

- **Recall** of the whole pipeline from a blank page: not possible on the first try (11:37), so that sitting was cancelled and nothing was scored. Restarted at 12:38 with questions only.
- **Q1** self-attention, the query is compared with the key ✓
- **Q2** cross-attention, which of Q, K, V comes from the decoder: answered K and V, then said they had misread it as the encoder. Not scored; re-checked in the chain.
- **Q3** steps from word 1 to word 50 in one self-attention layer: 1 ✓
- **Chain ✓** x_le → Q_le → softmax(Q_le · K_englishᵀ / √d) · V_english → enriched x_le. Q from the decoder, K and V from the English side: this also settles Q2. Precision given: K and V are computed from the encoder *output*.

**Gate:** advance to S20b, no new flags. The tracker is ticked after S20b.

**Next up (S20b), Lecture 2 synthesis:**

- **Video:** Lecture 9, 0:05:38–0:13:18, "Large Language Models" (8 min), or **notes** `CME295_1.md`, Lecture 2 §16. The blank-page recall didn't work in S20a: offer the video or reading first.
- **Extra (optional, for the RoPE flag):** `deep-dives/rope.md`, 5 min.
- **Prime question:** which two of q, k and v does RoPE rotate? Answer: two letters.

**S20b (2027-01-01), Lecture 2 synthesis:**

- **Q1 (RoPE flag) ✗** which two vectors RoPE rotates: said k and v again. Correct: q and k, because position must change the score q · k. Flag re-tested once, so removed; the question is in `questionnaire.md`.
- **Q2** MoE with the same total parameters: computation per token is lower ✓
- **Bad question (Q3):** "GQA makes something stored in GPU memory 4 times smaller, what is it called?" → rewritten as "what is the name of the stored K and V data?" → still misleading, because it mixed the KV cache and GQA, two independent concepts. Not scored (answer: SHM; correct: KV cache). The learner then defined GQA correctly: sharing keys and values across heads to save memory.
- **Chain ✓** longer conversation → K and V cached per token, head and block → GPU memory fills up.

**Gate:** advance to S21, no flags. S20a and S20b also count as the mixed re-test due after 10 sessions.

**Next up (S21), pretraining:**

- **Video:** Lecture 3, 0:03:36–0:17:15, "Pretraining" → "Cross-entropy loss" (14 min).
- **Notes (instead of the video):** `CME295_1.md`, Lecture 3 §1 The Two-Phase Training Pipeline, §2 Phase 1: Pre-Training.
- **Extra (optional, for today's gap):** `deep-dives/rope.md`, 5 min.
- **Prime question:** during pretraining, nobody labels the text by hand. Where does the correct answer for each prediction come from? Answer: one short phrase.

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

**S21 (2027-01-01), pretraining:**

- **Recap 1 (S18a)** order in a pre-norm block: normalization, then self-attention ✓ (with the formula x + SubLayer(Norm(x)); this was the S18a weakness).
- **Recap 2 (causal mask) ½** which words "cat" attends to in "The cat sat down": said "The". Missing: "cat" itself.
- **Q1** teacher forcing: the next input is the real word, not the predicted one ✓
- **Q2** lower probability for the real token → higher loss ✓
- **Bad question (Q3):** "A spam filter needs labels; where do the labels come from in pretraining?" → "Where does the system find the real next token 'sat'?" (the spam filter contrast was misleading). First version not scored.
- **Q3 rewritten** in the input sequence ✓
- **Chain ✓** "The cat" → predict the next token → compute the loss → update the weights → "sat" gets a higher probability.

**Gate:** advance to S22, no flags.

**Next up (S22), training data:**

- **Video:** Lecture 3, 0:17:15–0:22:18, "Data mixtures" (5 min).
- **Notes (instead of the video):** `CME295_1.md`, Lecture 3 §3 Training Data.
- **Extra (optional), for today's gap:** Jay Alammar, *The Illustrated GPT-2*, the part on masked self-attention.
- **Prime question:** you want a model to be better at writing code. What would you change in its pretraining data? Answer: one short phrase.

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

**S22 (2027-01-01), training data:**

- **Recap 1 (S21)** probability 1 for the real next token → loss 0 ✓
- **Recap 2 (causal mask)** "sat" attends to 3 tokens, itself included ✓ (the S21 gap is closed).
- **Q1** a page repeated 100 times → the model memorizes it ✓
- **Q2** comparing two datasets → keep the architecture identical ✓
- **Q3** second pass over the same dataset: answered "4" (the number of passes that still help), read as "performance goes up" ✓
- **Chain ✓** candidate mixtures → small models trained in parallel → best result → big model with the best mixture.

**Gate:** advance to S24, no flags. S23 (distributed training) moved to Lecture 5, after S44.

**Next up (S24), midtraining and long context:**

- **Video:** Lecture 3, 0:22:18–0:31:47, "Midtraining" → "Long context training" (9 min).
- **Extra (optional):** `deep-dives/rope.md`, 5 min, because long context training changes RoPE.
- **Prime question:** a model was trained only on texts of 4,000 tokens. What has it never seen when it reads token 100,000? Answer: one short phrase.

---

## S24 · Mid-Training + Long-Context Training
*Video: L3 0:22:18–0:31:47. Notes: none (review RoPE, S16)*

**Before you watch — write from memory:**
> RoPE has no learned parameters. Why might a model trained on 4,000 tokens still fail at 128,000?

**Self-Evaluation Questions:**

1. **Mid-training:** What changes compared with pre-training: the training objective or the data? Give the reason in one sentence.
   - ✓ / ✗

2. **Long context:** RoPE can compute a rotation for any position. Why does a model trained only on short sequences still get confused by long ones?
   - ✓ / ✗

3. **YaRN idea:** What do RoPE extension methods such as YaRN change, and what does this do to the long position differences?
   - ✓ / ✗

4. **Two difficulties:** Name the compute problem and the data problem of long-context training.
   - ✓ / ✗

**S24 (2027-01-01 and 02), midtraining and long context:**

- **Recap 1 (S22)** small models on different mixtures → choose the best mixture ✓
- **Recap 2 (S17)** name of the stored keys and values: KV cache ✓ (didn't come back in S20b; gap closed).
- **Q1** midtraining changes the data, not the task ✓
- **Q2** why RoPE confuses the model on long texts: the weights never saw those rotations ✓
- **Q3** text 10 times longer → 100 times more token pairs ✓
- **Chain ✓** much longer text → distances increase → YaRN lowers the rotation frequencies → rotations back in the range already seen.

**Gate:** advance to S25, no flags.

**Next up (S25), supervised finetuning and LoRA:**

- **Video:** Lecture 3, 0:31:47–0:46:37, "Supervised finetuning (SFT)" → "Low-Rank Adaptation (LoRA)" (15 min).
- **Notes (instead of the video):** `CME295_1.md`, Lecture 3 §10 Supervised Fine-Tuning, §13 LoRA.
- **Extra:** none, no gap today.
- **Prime question:** after pretraining, the model continues a question instead of answering it. What kind of examples would you train it on to fix this? Answer: one short phrase.

---

## S25 · SFT + LoRA
*Video: L3 0:31:47–0:46:37. Notes: sections 9, 10 and 13 in Lecture 3 notes*

**Before you watch — write from memory:**
> Why can't a base model answer questions helpfully? What data does SFT use? Which weights does LoRA train?

**Self-Evaluation Questions:**

1. **Base model failure:** Asked "Can I put my teddy bear in the washer?", a pre-trained model continues the text instead of answering. What in its training causes this?
   - ✓ / ✗

2. **SFT loss:** Which tokens contribute to the SFT loss, the prompt or the answer? Why?
   - ✓ / ✗

3. **LoRA math:** `ΔW = A × B`. For a 4096×4096 weight matrix and rank r=8, how many parameters are in ΔW, and how many in A and B together?
   - ✓ / ✗

4. **LoRA, why:** What stays frozen during LoRA fine-tuning, and what does that save?
   - ✓ / ✗

**S25 (2027-01-02), supervised finetuning and LoRA:**

- **Recap 1 (S24)** YaRN makes the rotations slower ✓
- **Recap 2 (S15)** what chooses the experts: said "gateway", accepted ✓ (exact word: gate, or router).
- **Q1** SFT examples: instruction + answer ✓
- **Q2** the SFT loss is computed on the response only ✓
- **Q3** LoRA trains B and A, W₀ is frozen ✓
- **Chain ✓** A and B are much smaller than the whole model → training only them needs much less memory and computation → fits on a small GPU. Precision given: W₀ must still be loaded, but it needs no gradients.

**Gate:** advance to S26, no flags.

**Next up (S26), preference tuning:**

- **Video:** Lecture 3, 0:46:37–1:01:49, "Preference tuning" → "Bradley-Terry formulation" (15 min).
- **Notes (instead of the video):** `CME295_1.md`, Lecture 3 §11 RLHF, the part on human preferences and the reward model.
- **Extra:** none, no gap today.
- **Prime question:** two answers to the same question are both correct, but one is friendlier. Which is easier for a person: writing the perfect answer, or saying which of the two is better? Answer: one short phrase.

---

## S26 · Preference Tuning + Reward Model
*Video: L3 0:46:37–1:01:49. Notes: section 11, steps 1–2, in Lecture 3 notes*

**Before you watch — write from memory:**
> What does SFT leave unsolved? What does a preference pair contain?

**Self-Evaluation Questions:**

1. **Why SFT isn't enough:** SFT only shows the model good answers. What does a preference pair add?
   - ✓ / ✗

2. **Reward model:** What are its input and its output?
   - ✓ / ✗

3. **Bradley-Terry:** The reward model gives two answers the same score. What probability does Bradley-Terry give that the first is preferred?
   - ✓ / ✗

**S26 (2027-01-02), preference tuning and the reward model:**

- **Recap 1 (S25)** LoRA keeps W₀ frozen ✓
- **Recap 2 (Lecture 1)** no positional information: the output for "dog" is the same in both word orders ✓
- **Q1** a preference pair adds the losing answer ✓
- **Q2** the reward model outputs a reward (a score) ✓
- **Q3 ✗** Bradley-Terry with equal scores: answered −log(0) = −1. Correct: sigmoid(0) = 0.5. The −log belongs to the training loss.
- **Chain ✓** preference → train the reward model → it can score new answers. Precision given: the person only says which answer wins; the scores come from the reward model.

**Gate:** advance to S27, no flags (light topic, one atomic step missed).

**Next up (S27), RLHF and DPO:**

- **Video:** Lecture 3, 1:01:49–1:12:08, "RLHF" → "Direct Preference Optimization (DPO)" (10 min).
- **Notes (instead of the video):** `CME295_1.md`, Lecture 3 §11 RLHF (the reinforcement learning step), §12 DPO.
- **Extra (optional), for today's gap:** Lecture 3 video, 0:54:44–1:01:49, "Bradley-Terry formulation" (7 min).
- **Prime question:** an LLM is trained only to get the highest possible score from a reward model. What could go wrong with its answers? Answer: one short phrase.

---

## S27 · RLHF + DPO
*Video: L3 1:01:49–1:12:08. Notes: section 11, step 3, and section 12 in Lecture 3 notes*

**Before you watch — write from memory:**
> How does the reward model change the LLM? What does DPO remove?

**Self-Evaluation Questions:**

1. **RLHF:** Which model's weights are updated in the reinforcement learning step, the LLM's or the reward model's?
   - ✓ / ✗

2. **Reward hacking:** Give one example of the LLM gaming the reward model. What does the KL penalty compare, and how does that limit the problem?
   - ✓ / ✗

3. **DPO:** Which RLHF component does DPO remove, and what data does it train on directly?
   - ✓ / ✗

---

## S28 · Reasoning Models
*Video: L3 1:12:08–1:20:56. Notes: none*

**Before you watch — write from memory:**
> How is asking for a chain of thought in the prompt different from a model that reasons by itself?

**Self-Evaluation Questions:**

1. **From prompt to training:** What is the limit of chain-of-thought prompting that reasoning models remove?
   - ✓ / ✗

2. **Verifiable rewards:** Why can math and coding answers be rewarded without a reward model?
   - ✓ / ✗

3. **Reward design:** Which two things does the reward described in the lecture check?
   - ✓ / ✗

4. **Cost:** Why do you pay for reasoning tokens even when you can't see them?
   - ✓ / ✗

---

## S29 · GRPO + On-Policy Distillation (overview)
*Video: L3 1:20:56–1:27:47. Notes: none; the details come in Lecture 4*

**Before you watch — write from memory:**
> If you sample several answers to the same question, how could you tell which ones to reinforce without a value model?

**Self-Evaluation Questions:**

1. **GRPO:** An answer's advantage is measured relative to what?
   - ✓ / ✗

2. **Sparse signal:** GRPO rewards the whole answer. What can't the model learn from that signal alone?
   - ✓ / ✗

3. **On-policy distillation:** Who generates the tokens, and who evaluates each of them?
   - ✓ / ✗

4. **Chain:** SFT is dense but off-policy; GRPO is on-policy but sparse. In one sentence, how does on-policy distillation get both advantages?
   - ✓ / ✗

---

## S30 · Evaluation + Key Takeaways (Synthesis)
> 🔁 **At the end, after recalling from memory:** watch the recap of Lecture 3, L9 0:13:18–0:17:01 (4 min), then write that lecture's 5 questions in `questionnaire.md`.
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

4. **Full synthesis:** Put these in training order and say in a few words what each adds: preference tuning, pre-training, reasoning (RL), SFT, long-context training, mid-training.
   - ✓ / ✗

5. **Explain to your team:** You're presenting to colleagues. How do you explain in 2 minutes why training an LLM is not just "run gradient descent and wait"? What are the three most important engineering decisions?
   - ✓ / ✗

---

---

## Optional project 2 · Reproduce GPT-2 (after S30)

*Added 2026-12-26, agreed with the learner. Not a session, not counted in the tracker. Do project 1 first.*

- **Why:** it covers the practical parts the 2026 videos skip: the optimizer, the learning rate schedule,
  numerical precision and gradient accumulation.
- **Follow:** Andrej Karpathy, [Let's reproduce GPT-2 (124M)](https://www.youtube.com/watch?v=l8pRSuU81PU)
  (about 4 hours). Split it into several sittings.
- **Hardware:** the full training run needs a rented GPU. Reading and following the code doesn't.
- **Use with it:** the "training mechanics" notes just below.

---

## Optional: training mechanics (from the notes, no 2026 video)

Old S24–S26 and the end of the old S29. Not part of the plan and not counted in the tracker. Use them
when needed: a project that trains a model needs the optimizer, gradient accumulation and precision.

### Optional · Numerical Precision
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

### Optional · Memory Optimization Tricks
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

### Optional · The Optimizer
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

### Optional · QLoRA + Adapter Merging
*Section 13 in Lecture 3 notes*

4. **QLoRA:** What two techniques does QLoRA combine? What memory reduction does it achieve for a 70B model (from ~280 GB to ~?)?
   - ✓ / ✗

5. **Adapter merging:** After LoRA fine-tuning, how do you deploy the model without added inference overhead?
   - ✓ / ✗

---

# PHASE 2 — LECTURES 4–8: NEW LEARNING

*For each lecture: watch one concept unit (~5–10 min), reconstruct, find the gap, evaluate.*  
*After completing each lecture, ask Claude to generate detailed notes (like `CME295_1.md`) for that lecture.*

---

## Lecture 4: Reinforcement Learning with LLMs (Sessions S31–S40)

**Topics (from the 2026 transcript):** policy gradient, importance sampling, PPO (advantage, clipping, KL penalty), link with DPO, GRPO and its limits, on-policy distillation.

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
| S40 · Synthesis | Full lecture synthesis, then the L4 recap (L9 0:17:01–0:20:54) and 5 questions for `questionnaire.md` | |

---

## Lecture 5: LLM Systems (Sessions S41–S50, and S23 after S44)

**Topics (from the 2026 transcript):** flash attention, parallelism (data/ZeRO, tensor, pipeline, context, expert), latency and memory at inference, KV cache, paged attention, GQA, MLA, speculative decoding, multi-token prediction.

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
| S23 · Distributed training | Questions in its own section, below | |
| S45 | | |
| S46 | | |
| S47 | | |
| S48 | | |
| S49 | | |
| S50 · Synthesis | Full lecture synthesis, then the L5 recap (L9 0:20:54–0:26:29) and 5 questions for `questionnaire.md` | |

---

## S23 · Training Infrastructure + Distributed Training
*Video: L5 0:50:48–1:06:10, "Distributed training" → "Context parallelism (CP)" (15 min). Notes: sections 4–5 in Lecture 3 notes*

> Moved here from Lecture 3 on 2027-01-01, because the 2026 video covers it in Lecture 5. Do it after S44, when the flash attention chapter is finished.
>
> **Prime question:** a model is too big to fit in the memory of one GPU. What could you split across several GPUs? Answer: one short phrase.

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

## Lecture 6: AI Agents (Sessions S51–S60)

**Topics (from the 2026 transcript):** RAG (retrieval, re-ranking, metrics), tool calling and tool selection, MCP, prompt caching, harness, ReAct, compaction, memory, coding agents.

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
| S60 · Synthesis | Full lecture synthesis, then the L6 recap (L9 0:26:29–0:29:17) and 5 questions for `questionnaire.md` | |

---

## Lecture 7: LLM Evaluation (Sessions S61–S68)

**Topics (from the 2026 transcript):** human ratings and Cohen's kappa, pass@k, BLEU/METEOR, LLM-as-a-judge and its biases, agent failure modes, benchmarks, benchmaxxing, Pareto frontier.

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
| S68 · Synthesis | Full lecture synthesis, then the L7 recap (L9 0:29:17–0:33:12) and 5 questions for `questionnaire.md` | |

---

## Lecture 8: Diffusion LLMs (Sessions S69–S76)

**Topics (from the 2026 transcript):** limits of autoregressive generation, continuous and discrete diffusion, masking, loss (ELBO), training and inference, remasking, speed, training signal.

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
| S76 · Synthesis | Full lecture synthesis, then the L8 recap (L9 0:33:12–0:37:35) and 5 questions for `questionnaire.md` | |

---

---

# PHASE 3 — LECTURE 9 AND END OF COURSE (S77–S80)

## S77 · Multimodality
*Video: L9 0:37:35–0:54:03 (16 min). Light: how an image becomes tokens (ViT), and the ways to combine image and text.*

## S78 · Decision Models + Looped Transformers + Other Directions
*Video: L9 0:54:03–1:09:31 (15 min). Light: why an LLM's confidence can't be trusted as a probability, and what looping a layer helps with.*

## S79 · Final Questionnaire, Lectures 1–4
## S80 · Final Questionnaire, Lectures 5–8 + Next Steps

**Questionnaire:** `questionnaire.md`, 5 short questions per lecture, 40 in total. It grows during the
course: Claude adds a lecture's questions at its synthesis session, choosing the main ideas and the
points the learner missed.

- Closed book, one question per message, no retries, 20 questions per session.
- Result: a score per lecture. For each miss, the correct answer and the video minute to watch again.
- About 2 weeks later, ask only the missed ones again.
- S80 also has a short video on where to find news: L9 1:41:00–1:44:06 (3 min). The rest of the closing
  thoughts (1:09:31–1:41:00, how the industry uses agents) is optional.

**Optional big-picture questions, from memory:**

1. Draw the architecture of a modern LLM (decoder-only) and label every component.
2. Describe the full training pipeline from raw text to deployed assistant in 10 steps.
3. Name and explain the five most important engineering improvements made to the original 2017 Transformer.
4. Explain to a non-technical executive why fine-tuning a base model for a specific business task is feasible and affordable.
5. What is the most surprising thing you learned in this course? Can you explain why it surprised you?

## After the course: staying up to date with papers

One 30-min sitting a week, one paper. Lecture 9 says a new model now comes out about every 10 days,
so the aim is to notice what changes in the Transformer, not to read everything.

1. **Choose (5 min):** Hugging Face trending papers, labs' technical reports, the authors' cheat sheet.
   Take a paper only if it changes something you studied (attention, positions, MoE, training, inference).
2. **Read (15 min):** abstract, main figure, main results table. Skip the proofs.
3. **Write (10 min), one card in `papers/`:** what problem, what changes compared with what I know, what
   evidence, what it costs, one question left open.

Start with two that reuse the course: the **DeepSeek-V3** technical report (MoE, MLA, multi-token
prediction) and **DeepSeek-R1** (GRPO, reasoning). Then the newest open-model report at that time.
A first try fits after S30, when R1 is already understandable.

## Project

At the end of the course, after S80 (learner, 2026-12-25). Which one is still to be discussed:

- **A. Mini GPT** (Claude's suggestion): a small GPT in PyTorch, 2017 style, then add RMSNorm, RoPE, KV
  cache and GQA one at a time and measure each. Lectures 1, 2, 5.
- **B. Fine-tuning:** adapt a small open model with LoRA, compare before and after. Lectures 3, 7.
- **C. Course assistant:** answers from the notes and transcripts, with an evaluation. Lectures 6, 7.

---

*Schedule built for Stanford CME295 — Transformers & LLMs (Autumn 2026)*  
*Learning protocol based on retrieval practice (Roediger & Karpicke, 2006) and desirable difficulties (Bjork, 1994).*
