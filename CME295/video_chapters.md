# CME295 video chapters

Official chapter times from the Stanford Online YouTube videos (Autumn 2025), read on
2026-12-24. Use these for the agenda's video line. Finer cuts inside a chapter aren't
known: use the whole chapter, or ask the learner where they stopped.

## Which part to watch for each session

Matched by chapter title. "—" = no matching chapter: use the notes instead.

| Session | Video part | Min |
| --- | --- | --- |
| S09 ★ | L1 1:13:53–1:29:53 Transformer architecture | 16 |
| S10 | L1 1:29:53–1:41:59 Detailed example | 12 |
| S11 | L2 0:01:30–0:10:37 Recap of Transformers | 9 |
| S12 | L2 1:11:38–1:33:24 BERT deep dive | 22 |
| S13 ★ | L2 1:02:42–1:11:38 Transformer-based models | 9 |
| S14 | L3 0:03:43–0:07:37 LLM definition; L4 0:16:34–0:24:49 Scaling laws | 12 |
| S15 ★ | L3 0:07:37–0:15:47 MoE, dense and sparse; then 0:15:47–0:36:35 MoE in LLMs | 8 + 21 |
| S16 ★ | L2 0:31:02–0:43:42 RoPE | 13 |
| S17 ★ | L2 0:50:39–1:02:42 Sparse attention, sharing heads; then L3 1:25:00–1:33:09 KV cache | 12 + 8 |
| S18 ★ | L2 0:43:42–0:50:39 Layer normalization; then L3 0:36:35–1:04:53 Response generation to temperature | 7 + 28 |
| S19 | L3 1:07:07–1:25:00 Prompting, in-context learning, chain-of-thought | 18 |
| S20 | — (synthesis) |  |
| S21 | L4 0:07:19–0:13:26 Pretraining | 6 |
| S22 | — |  |
| S23 | L4 0:24:49–0:38:26 Training optimizations, ZeRO, model parallelism | 14 |
| S24 | L4 0:52:37–1:02:31 Quantization, mixed precision | 10 |
| S25 | L4 0:38:26–0:52:37 Flash Attention | 14 |
| S26 | — |  |
| S27 | L4 1:02:31–1:09:21 Supervised finetuning | 7 |
| S28 | L5 0:17:43–0:28:24 RLHF overview | 11 |
| S29 | L5 1:29:47–1:47:41 DPO; then L4 1:37:53–1:47:27 LoRA, QLoRA | 18 + 10 |
| S30 | — (synthesis) |  |

S31 onwards: take the next unwatched chapters of Lectures 4–8, about 10 min per session.

## Lecture 1: Transformer

<https://www.youtube.com/watch?v=Ub3GoFaUcds>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:03:54 | 4 | Introduction |
| 0:03:54 | 0:09:40 | 6 | Class logistics |
| 0:09:40 | 0:22:57 | 13 | NLP overview |
| 0:22:57 | 0:30:28 | 8 | Tokenization |
| 0:30:28 | 0:53:23 | 23 | Word representation |
| 0:53:23 | 1:06:47 | 13 | Recurrent neural networks |
| 1:06:47 | 1:13:53 | 7 | Self-attention mechanism |
| 1:13:53 | 1:29:53 | 16 | Transformer architecture |
| 1:29:53 | 1:41:59 | 12 | Detailed example |

## Lecture 2: Transformer-Based Models & Tricks

<https://www.youtube.com/watch?v=yT84Y5zCnaA>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:01:30 | 2 | Introduction |
| 0:01:30 | 0:10:37 | 9 | Recap of Transformers |
| 0:10:37 | 0:15:36 | 5 | Overview of position embeddings |
| 0:15:36 | 0:25:56 | 10 | Sinusoidal embeddings |
| 0:25:56 | 0:31:02 | 5 | T5 bias, ALiBi |
| 0:31:02 | 0:43:42 | 13 | RoPE |
| 0:43:42 | 0:50:39 | 7 | Layer normalization |
| 0:50:39 | 0:55:38 | 5 | Sparse attention |
| 0:55:38 | 1:02:42 | 7 | Sharing attention heads |
| 1:02:42 | 1:11:38 | 9 | Transformer-based models |
| 1:11:38 | 1:33:24 | 22 | BERT deep dive |
| 1:33:24 | 1:43:30 | 10 | BERT finetuning |
| 1:43:30 | 1:47:19 | 4 | Extensions of BERT |

## Lecture 3: Transformers & Large Language Models

<https://www.youtube.com/watch?v=Q5baLehv5So>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:01:02 | 1 | Introduction |
| 0:01:02 | 0:03:43 | 3 | Recap of Transformers-based models |
| 0:03:43 | 0:07:37 | 4 | LLM definition |
| 0:07:37 | 0:12:43 | 5 | Mixture of Experts |
| 0:12:43 | 0:15:47 | 3 | Dense & Sparse MoE |
| 0:15:47 | 0:36:35 | 21 | MoE in LLMs |
| 0:36:35 | 0:38:34 | 2 | Response generation |
| 0:38:34 | 0:46:36 | 8 | Greedy decoding & beam search |
| 0:46:36 | 0:52:24 | 6 | Sampling-based methods |
| 0:52:24 | 1:04:53 | 12 | Impact of temperature on predictions |
| 1:04:53 | 1:07:07 | 2 | Guided decoding |
| 1:07:07 | 1:14:09 | 7 | Prompting strategies |
| 1:14:09 | 1:18:35 | 4 | In-context learning |
| 1:18:35 | 1:25:00 | 6 | Chain-of-thought, self-consistency |
| 1:25:00 | 1:33:09 | 8 | Inference optimizations with KV cache |
| 1:33:09 | 1:48:45 | 16 | PagedAttention, MLA |

## Lecture 4: LLM Training

<https://www.youtube.com/watch?v=VlA_jt_3Qc4>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:07:19 | 7 | Introduction |
| 0:07:19 | 0:13:26 | 6 | Pretraining |
| 0:13:26 | 0:16:34 | 3 | FLOPs, FLOPS |
| 0:16:34 | 0:24:49 | 8 | Scaling laws, Chinchilla law |
| 0:24:49 | 0:31:09 | 6 | Training optimizations overview |
| 0:31:09 | 0:35:51 | 5 | Data parallelism with ZeRO |
| 0:35:51 | 0:38:26 | 3 | Model parallelism |
| 0:38:26 | 0:52:37 | 14 | Flash Attention |
| 0:52:37 | 0:56:00 | 3 | Quantization |
| 0:56:00 | 1:02:31 | 7 | Mixed precision training |
| 1:02:31 | 1:09:21 | 7 | Supervised finetuning |
| 1:09:21 | 1:37:53 | 29 | Instruction tuning |
| 1:37:53 | 1:45:16 | 7 | Parameter-efficient finetuning with LoRA |
| 1:45:16 | 1:47:27 | 2 | QLoRA |

## Lecture 5: LLM tuning

<https://www.youtube.com/watch?v=PmW_TMQ3l0I>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:04:50 | 5 | Introduction |
| 0:04:50 | 0:11:31 | 7 | Preference tuning |
| 0:11:31 | 0:17:43 | 6 | Data collection |
| 0:17:43 | 0:28:24 | 11 | RLHF overview |
| 0:28:24 | 0:29:46 | 1 | Reward model |
| 0:29:46 | 0:46:02 | 16 | Bradley-Terry formulation |
| 0:46:02 | 0:53:54 | 8 | Reinforcement learning |
| 0:53:54 | 0:57:56 | 4 | PPO |
| 0:57:56 | 1:03:39 | 6 | Advantage, value function |
| 1:03:39 | 1:16:20 | 13 | PPO variants: Clip, KL-penalty |
| 1:16:20 | 1:19:58 | 4 | Challenges |
| 1:19:58 | 1:22:43 | 3 | On-policy vs off-policy |
| 1:22:43 | 1:29:47 | 7 | Best-of-N |
| 1:29:47 | 1:47:41 | 18 | DPO |

## Lecture 6: LLM Reasoning

<https://www.youtube.com/watch?v=k5Fh-UgTuCo>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:12:43 | 13 | Introduction |
| 0:12:43 | 0:27:49 | 15 | Reasoning models |
| 0:27:49 | 0:32:04 | 4 | Benchmarks |
| 0:32:04 | 0:48:07 | 16 | Pass@k metric |
| 0:48:07 | 0:57:44 | 10 | Scaling with RL |
| 0:57:44 | 1:06:03 | 8 | GRPO |
| 1:06:03 | 1:16:14 | 10 | Comparison between GRPO and PPO |
| 1:16:14 | 1:25:00 | 9 | Length bias |
| 1:25:00 | 1:29:38 | 5 | DAPO, Dr. GRPO |
| 1:29:38 | 1:47:10 | 18 | DeepSeek R1 recipe |

## Lecture 7: Agentic LLMs

<https://www.youtube.com/watch?v=h-7S6HNq0Vg>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:06:38 | 7 | Introduction |
| 0:06:38 | 0:27:39 | 21 | RAG overview |
| 0:27:39 | 0:34:25 | 7 | Similarity search with SBERT and bi-encoders |
| 0:34:25 | 0:37:54 | 3 | Heuristic search with BM25 |
| 0:37:54 | 0:41:00 | 3 | HyDE and contextual retrieval |
| 0:41:00 | 0:45:24 | 4 | Prompt caching |
| 0:45:24 | 0:47:49 | 2 | Re-ranking with cross-encoders |
| 0:47:49 | 0:59:28 | 12 | Retrieval evaluation with NDCG, MRR |
| 0:59:28 | 1:26:22 | 27 | Tool calling |
| 1:26:22 | 1:29:17 | 3 | Tool selection |
| 1:29:17 | 1:31:56 | 3 | Model Context Protocol (MCP) |
| 1:31:56 | 1:42:16 | 10 | Agents with ReAct |
| 1:42:16 | 1:49:22 | 7 | Safety and closing thoughts |

## Lecture 8: LLM Evaluation

<https://www.youtube.com/watch?v=8fNP4N46RRo>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:07:08 | 7 | Introduction |
| 0:07:08 | 0:18:24 | 11 | Inter-rater agreement metrics |
| 0:18:24 | 0:21:00 | 3 | Rule-based metrics |
| 0:21:00 | 0:28:00 | 7 | METEOR, BLEU ROUGE |
| 0:28:00 | 0:33:44 | 6 | LLM-as-a-judge |
| 0:33:44 | 0:36:48 | 3 | Structured outputs |
| 0:36:48 | 0:38:47 | 2 | Variants |
| 0:38:47 | 0:47:22 | 9 | Position, verbosity, self-enhancement bias |
| 0:47:22 | 0:54:06 | 7 | Best practices |
| 0:54:06 | 1:00:15 | 6 | Factuality |
| 1:00:15 | 1:23:50 | 24 | Agent evaluation |
| 1:23:50 | 1:25:12 | 1 | Benchmarks |
| 1:25:12 | 1:29:34 | 4 | Knowledge with MMLU |
| 1:29:34 | 1:33:57 | 4 | Reasoning AIME, PIQA |
| 1:33:57 | 1:36:15 | 2 | Coding with SWE-bench |
| 1:36:15 | 1:40:51 | 5 | Safety with HarmBench |
| 1:40:51 | 1:49:25 | 9 | Agents with Tau-Bench |
