# Course questionnaire

Five short questions per lecture, for S79 and S80. Closed book. Claude adds each lecture's questions
at its synthesis session, worded as in `question_guidelines.md`. Answers are folded: open them after
answering.

## Lecture 1: Transformers

1. An RNN encoder reads a sentence. Why can't it process all the words at the same time?
   Answer: one sentence, with a "because".
2. One self-attention head processes a sentence of n tokens. What is the shape of QKᵀ?
   Answer: a shape (rows × columns).
3. In a translation Transformer, which component's output is used to compute K and V in the decoder's
   cross-attention? Answer: name the component.
4. Why does the 2017 Transformer add a positional encoding to the token embeddings?
   Answer: one sentence, with a "because".
5. Chain: no causal mask during training → … → bad translations at inference. Fill in the middle links.
   Answer: one line of arrows.

<details>
<summary>Answers</summary>

1. Because the hidden state of each word is computed from the hidden state of the previous word.
2. n × n: one score for each pair of tokens.
3. The encoder (its last layer).
4. Because self-attention on its own takes no account of word order.
5. Each position can see the next word → the decoder learns to copy it → at inference the next word
   doesn't exist yet, so there is nothing to copy.

</details>

## Lecture 2: Large Language Models

1. A decoder-only LLM continues a text. Which component of the 2017 translation Transformer does it
   leave out? Answer: one word.
2. RoPE adds a token's position by rotating two of its three vectors q, k and v. Which two?
   Answer: two letters.
3. Two LLMs have the same total number of parameters. One has ordinary feed-forward layers, the other
   sparse mixture-of-experts layers. Which one does less computation per token? Answer: name it.
4. An LLM generates text one token at a time and stores two vectors of every earlier token, to avoid
   recomputing them. What is this stored data called? Answer: one or two words.
5. Chain: the conversation gets longer → … → GPU memory fills up. Fill in the middle links.
   Answer: one line of arrows.

<details>
<summary>Answers</summary>

1. The encoder.
2. q and k: position must change the score, and the score is q · k.
3. The mixture-of-experts one: only the chosen experts run for each token.
4. The KV cache.
5. More tokens → more K and V vectors to store, for every head and every layer → the KV cache grows.

</details>
