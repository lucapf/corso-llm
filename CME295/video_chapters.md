# CME295 video chapters (Autumn 2026)

Official chapter times of the videos the learner uses, in `CME295/videos/` (local only,
not in git). Read from Stanford Online on YouTube on 2026-12-24. For a cut inside a
chapter, ask the learner where they stopped.

## Which part to watch for each session

Matched by chapter title. "—" = no matching chapter: use the notes instead.

| Session | Video part | Min |
| --- | --- | --- |
| S09 ★ | L1 1:16:27–1:27:35 Transformer Encoder → Computational tricks | 11 |
| S10 | L1 1:27:35–1:44:28 End-to-end example | 17 |
| S11 | L2 0:00:00–0:04:47 Introduction | 5 |
| S12 | L2 0:04:47–0:13:47 BERT and encoder-only models | 9 |
| S13 ★ | L2 0:13:47–0:19:23 GPT and decoder-only models → Encoder-decoder versus decoder-only | 6 |
| S14 | L2 0:19:23–0:29:05 Scaling laws → Large Language Model definition | 10 |
| S15 ★ | L2 0:29:05–0:45:36 Mixture of experts (MoE) → Load balancing loss | 17 |
| S16 ★ | L2 0:45:36–1:01:58 Position embeddings; then L2 1:01:58–1:09:28 Rotary position embeddings (RoPE) | 16 + 8 |
| S17 ★ | L2 1:09:28–1:18:13 Sliding Window Attention (SWA) → Group Query Attention (GQA); then L5 1:22:49–1:24:30 KV caching | 9 + 2 |
| S18 ★ | L2 1:18:13–1:35:22 Pre-Norm versus Post-Norm → Next token prediction | 17 |
| S19 | L2 1:35:22–1:43:14 Prompting → Chain of Thought (CoT) | 8 |
| S20 | L9 0:00:59–0:05:38 Lecture 1 recap (S20a); L9 0:05:38–0:13:18 Lecture 2 recap (S20b) | 5 + 8 |
| S21 | L3 0:03:36–0:17:15 Pretraining → Cross-entropy loss | 14 |
| S22 | L3 0:17:15–0:22:18 Data mixtures | 5 |
| S24 | L3 0:22:18–0:31:47 Midtraining → Long context training | 9 |
| S25 | L3 0:31:47–0:46:37 Supervised finetuning (SFT) → Low-Rank Adaptation (LoRA) | 15 |
| S26 | L3 0:46:37–1:01:49 Preference tuning → Bradley-Terry formulation | 15 |
| S27 | L3 1:01:49–1:12:08 RLHF → Direct Preference Optimization (DPO) | 10 |
| S28 | L3 1:12:08–1:20:56 Reasoning | 9 |
| S29 | L3 1:20:56–1:27:47 GRPO → On-Policy Distillation (OPD) | 7 |
| S30 | L3 1:27:47–1:44:31 End-to-end example | 17 |
| S23 (after S44) | L5 0:50:48–1:06:10 Distributed training → Context parallelism (CP) | 15 |
| S77 | L9 0:37:35–0:54:03 Multimodality | 16 |
| S78 | L9 0:54:03–1:09:31 Jev and decision models → Other research directions | 15 |
| S80 | L9 1:41:00–1:44:06, inside Closing thoughts: where to find news | 3 |

S31–S76: take the next unwatched chapters of Lectures 4–8, about 10 min per session.
The recaps in L9 0:00:59–0:37:35 go at the end of each lecture's synthesis session (Lecture 1 in S20a, then S20,
S30, S40, S50, S60, S68, S76).

## Lecture 1: Transformers

<https://www.youtube.com/watch?v=114i2Kz-LZA>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:03:43 | 4 | Welcome |
| 0:03:43 | 0:05:01 | 1 | Difference from last year’s edition |
| 0:05:01 | 0:12:42 | 8 | Class logistics |
| 0:12:42 | 0:16:56 | 4 | Timeline |
| 0:16:56 | 0:37:27 | 21 | Tokenization |
| 0:37:27 | 0:48:26 | 11 | Word2vec (CBOW, Skip-gram) |
| 0:48:26 | 0:55:18 | 7 | RNN, LSTM |
| 0:55:18 | 0:57:16 | 2 | Attention |
| 0:57:16 | 0:59:54 | 3 | Self-attention mechanism |
| 0:59:54 | 1:09:35 | 10 | Query, key, value |
| 1:09:35 | 1:12:19 | 3 | Transformer architecture |
| 1:12:19 | 1:16:27 | 4 | Input |
| 1:16:27 | 1:18:19 | 2 | Transformer Encoder |
| 1:18:19 | 1:22:16 | 4 | Transformer Decoder |
| 1:22:16 | 1:27:35 | 5 | Computational tricks |
| 1:27:35 | 1:44:28 | 17 | End-to-end example |

## Lecture 2: Large Language Models

<https://www.youtube.com/watch?v=GaIeu3npx04>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:04:47 | 5 | Introduction |
| 0:04:47 | 0:13:47 | 9 | BERT and encoder-only models |
| 0:13:47 | 0:16:10 | 2 | GPT and decoder-only models |
| 0:16:10 | 0:19:23 | 3 | Encoder-decoder versus decoder-only |
| 0:19:23 | 0:26:49 | 7 | Scaling laws |
| 0:26:49 | 0:29:05 | 2 | Large Language Model definition |
| 0:29:05 | 0:33:11 | 4 | Mixture of experts (MoE) |
| 0:33:11 | 0:36:03 | 3 | MoE-based LLMs |
| 0:36:03 | 0:45:36 | 10 | Load balancing loss |
| 0:45:36 | 1:01:58 | 16 | Position embeddings |
| 1:01:58 | 1:09:28 | 8 | Rotary position embeddings (RoPE) |
| 1:09:28 | 1:13:15 | 4 | Sliding Window Attention (SWA) |
| 1:13:15 | 1:18:13 | 5 | Group Query Attention (GQA) |
| 1:18:13 | 1:19:41 | 1 | Pre-Norm versus Post-Norm |
| 1:19:41 | 1:21:09 | 1 | LayerNorm versus RMSNorm |
| 1:21:09 | 1:35:22 | 14 | Next token prediction |
| 1:35:22 | 1:38:38 | 3 | Prompting |
| 1:38:38 | 1:41:42 | 3 | Context rot |
| 1:41:42 | 1:43:14 | 2 | Chain of Thought (CoT) |

## Lecture 3: LLM training

<https://www.youtube.com/watch?v=S3bCDcJhz4s>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:03:36 | 4 | Introduction |
| 0:03:36 | 0:10:33 | 7 | Pretraining |
| 0:10:33 | 0:17:15 | 7 | Cross-entropy loss |
| 0:17:15 | 0:22:18 | 5 | Data mixtures |
| 0:22:18 | 0:23:41 | 1 | Midtraining |
| 0:23:41 | 0:31:47 | 8 | Long context training |
| 0:31:47 | 0:40:15 | 8 | Supervised finetuning (SFT) |
| 0:40:15 | 0:46:37 | 6 | Low-Rank Adaptation (LoRA) |
| 0:46:37 | 0:54:44 | 8 | Preference tuning |
| 0:54:44 | 1:01:49 | 7 | Bradley-Terry formulation |
| 1:01:49 | 1:05:38 | 4 | Reinforcement Learning from Human Feedback (RLHF) |
| 1:05:38 | 1:12:08 | 6 | Direct Preference Preference Optimization (DPO) |
| 1:12:08 | 1:20:56 | 9 | Reasoning |
| 1:20:56 | 1:23:31 | 3 | Group Relative Policy Optimization (GRPO) |
| 1:23:31 | 1:27:47 | 4 | On-Policy Distillation (OPD) |
| 1:27:47 | 1:44:31 | 17 | End-to-end example |

## Lecture 4: Reinforcement Learning with LLMs

<https://www.youtube.com/watch?v=3Vaj0Oka_t4>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:06:35 | 7 | Introduction |
| 0:06:35 | 0:09:32 | 3 | RL setup |
| 0:09:32 | 0:12:23 | 3 | Reward design |
| 0:12:23 | 0:17:12 | 5 | Policy gradient |
| 0:17:12 | 0:23:50 | 7 | Derivation of the gradient |
| 0:23:50 | 0:25:51 | 2 | REINFORCE |
| 0:25:51 | 0:33:22 | 8 | Importance sampling ratio |
| 0:33:22 | 0:40:34 | 7 | Challenges of policy gradients |
| 0:40:34 | 0:42:49 | 2 | Proximal Policy Optimization (PPO) |
| 0:42:49 | 0:51:16 | 8 | Value function and advantage |
| 0:51:16 | 0:53:03 | 2 | Policy ratio |
| 0:53:03 | 0:57:45 | 5 | Ratio clipping |
| 0:57:45 | 0:59:48 | 2 | KL Penalty |
| 0:59:48 | 1:07:29 | 8 | Connection with DPO |
| 1:07:29 | 1:09:42 | 2 | Group Relative Policy Optimization (GRPO) |
| 1:09:42 | 1:18:25 | 9 | Comparison of GRPO and PPO |
| 1:18:25 | 1:22:41 | 4 | Limitations of GRPO |
| 1:22:41 | 1:25:17 | 3 | DAPO, Dr. GRPO |
| 1:25:17 | 1:39:32 | 14 | On-Policy Distillation (OPD) |
| 1:39:32 | 1:43:26 | 4 | Self (OPSD) and Multi-Teacher (OPD) variants |

## Lecture 5: LLM Systems

<https://www.youtube.com/watch?v=25KIyaeI_Fg>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:09:12 | 9 | Introduction |
| 0:09:12 | 0:50:48 | 42 | Flash attention |
| 0:50:48 | 0:54:25 | 4 | Distributed training |
| 0:54:25 | 0:55:30 | 1 | Data parallelism (DP) |
| 0:55:30 | 1:00:29 | 5 | Zero Redundancy Optimizer (ZeRO) |
| 1:00:29 | 1:02:05 | 2 | Tensor parallelism (TP) |
| 1:02:05 | 1:04:12 | 2 | Pipeline parallelism (PP) |
| 1:04:12 | 1:06:10 | 2 | Context parallelism (CP) |
| 1:06:10 | 1:09:52 | 4 | Expert parallelism (EP) |
| 1:09:52 | 1:22:49 | 13 | Inference optimizations |
| 1:22:49 | 1:24:30 | 2 | KV caching |
| 1:24:30 | 1:28:01 | 4 | Paged attention |
| 1:28:01 | 1:30:43 | 3 | Grouped-query attention (GQA) |
| 1:30:43 | 1:32:40 | 2 | Multi-head latent attention (MLA) |
| 1:32:40 | 1:45:27 | 13 | Speculative decoding |
| 1:45:27 | 1:47:01 | 2 | Multi-token prediction (MTP) |

## Lecture 6: AI Agents

<https://www.youtube.com/watch?v=nU2a2lm6vDE>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:08:53 | 9 | Introduction |
| 0:08:53 | 0:17:12 | 8 | Retrieval-augmented generation (RAG) |
| 0:17:12 | 0:28:36 | 11 | Candidate retrieval (bi-encoder, cross-encoder, BM25) |
| 0:28:36 | 0:35:16 | 7 | Re-ranking |
| 0:35:16 | 0:44:31 | 9 | Retrieval evaluation (NDCG, MRR, precision, recall) |
| 0:44:31 | 1:08:18 | 24 | Tool calling |
| 1:08:18 | 1:12:42 | 4 | Tool selection |
| 1:12:42 | 1:22:53 | 10 | Model context protocol (MCP) |
| 1:22:53 | 1:24:26 | 2 | Harness engineering |
| 1:24:26 | 1:29:02 | 5 | Reason + Act (ReAct) |
| 1:29:02 | 1:31:00 | 2 | Context compaction |
| 1:31:00 | 1:33:37 | 3 | Memory |
| 1:33:37 | 1:38:53 | 5 | Coding agents |
| 1:38:53 | 1:40:43 | 2 | Discussion |

## Lecture 7: LLM Evaluation

<https://www.youtube.com/watch?v=uoSynlTDyMs>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:06:11 | 6 | Introduction |
| 0:06:11 | 0:08:53 | 3 | Human ratings |
| 0:08:53 | 0:14:41 | 6 | Cohen’s kappa |
| 0:14:41 | 0:17:14 | 3 | Rule-based metrics |
| 0:17:14 | 0:28:55 | 12 | Pass@k |
| 0:28:55 | 0:33:48 | 5 | BLEU, METEOR ROUGE |
| 0:33:48 | 0:38:17 | 4 | LLM-as-a-Judge |
| 0:38:17 | 0:41:46 | 3 | Prompt hillclimbing |
| 0:41:46 | 0:44:27 | 3 | Structured outputs |
| 0:44:27 | 0:53:34 | 9 | Position, verbosity, self-enhancement bias |
| 0:53:34 | 1:12:32 | 19 | Agent evaluation |
| 1:12:32 | 1:24:05 | 12 | Benchmarks with Artificial Analysis |
| 1:24:05 | 1:34:05 | 10 | Benchmaxxing |
| 1:34:05 | 1:42:40 | 9 | Pareto frontier |
| 1:42:40 | 1:44:59 | 2 | Best practices |

## Lecture 8: Diffusion LLMs

<https://www.youtube.com/watch?v=rkByitBwAQo>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:04:01 | 4 | Introduction |
| 0:04:01 | 0:08:57 | 5 | Limitations of autoregressive paradigm |
| 0:08:57 | 0:20:20 | 11 | Motivation behind diffusion |
| 0:20:20 | 0:34:14 | 14 | Continuous diffusion |
| 0:34:14 | 0:38:23 | 4 | Discrete diffusion |
| 0:38:23 | 0:48:55 | 11 | Masking |
| 0:48:55 | 1:01:37 | 13 | Objective of masked diffusion |
| 1:01:37 | 1:09:24 | 8 | Derivation of ELBO |
| 1:09:24 | 1:22:39 | 13 | Loss derivation |
| 1:22:39 | 1:24:07 | 1 | Training |
| 1:24:07 | 1:26:24 | 2 | Inference |
| 1:26:24 | 1:29:38 | 3 | Discussion |
| 1:29:38 | 1:33:24 | 4 | Remasking |
| 1:33:24 | 1:42:38 | 9 | Inference speed |
| 1:42:38 | 1:46:50 | 4 | Training signal |
| 1:46:50 | 1:48:06 | 1 | Conclusion |

## Lecture 9: Trending Topics

<https://www.youtube.com/watch?v=gx4J9WvG1cY>

| From | To | Min | Chapter |
| --- | --- | --- | --- |
| 0:00:00 | 0:00:59 | 1 | Introduction |
| 0:00:59 | 0:05:38 | 5 | Transformers |
| 0:05:38 | 0:13:18 | 8 | Large Language Models |
| 0:13:18 | 0:17:01 | 4 | LLM training |
| 0:17:01 | 0:20:54 | 4 | Reinforcement learning with LLMs |
| 0:20:54 | 0:26:29 | 6 | LLM systems |
| 0:26:29 | 0:29:17 | 3 | AI Agents |
| 0:29:17 | 0:33:12 | 4 | LLM evaluation |
| 0:33:12 | 0:37:35 | 4 | Diffusion LLMs |
| 0:37:35 | 0:54:03 | 16 | Multimodality |
| 0:54:03 | 1:06:08 | 12 | Jev and decision models |
| 1:06:08 | 1:07:54 | 2 | Looped Transformers |
| 1:07:54 | 1:09:31 | 2 | Other research directions |
| 1:09:31 | 1:44:12 | 35 | Closing thoughts |
| 1:44:12 | 1:45:13 | 1 | Thank you! |
