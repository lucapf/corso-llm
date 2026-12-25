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
