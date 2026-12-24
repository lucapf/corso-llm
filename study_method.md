# Study method

A method for studying any course or subject with Claude as the tutor, 30 minutes
at a time. It doesn't depend on the topic. Give this file to Claude together with
the course material.

**In one line:** short sessions, one clear question at a time, deep only on what
serves the goal, and new material in every session.

## 1. Start a new course

1. **Write the goal** in one sentence: what you want to understand or be able to do.
2. **Collect the material:** syllabus, notes, videos, book chapters.
3. **Split it into sessions** of about 30 minutes, one topic each, grouped by lecture
   or chapter. End each group with a synthesis session.
4. **Choose the core topics:** the few that the goal really depends on, at most 1 in 5
   sessions. Mark them with ★. All the others are light.
5. **Create the schedule** from the template in section 9. It is the single source of
   truth: plan, progress, answers and scores.

Prompt to start:

> Read `study_method.md`. I want to study [subject]. My goal is [goal]. The material
> is [files or links]. Propose the sessions and the core topics, and wait for my OK
> before creating the schedule.

## 2. Pace and depth

The main risk is never reaching the end, so progress comes before perfection.

| | Core topic (★) | Light topic |
| --- | --- | --- |
| Questions | about 8 | at most 4 |
| Depth | full mechanism and the reasons behind it | the depth the course gives it |
| If an answer is missed | one hint, one retry | correct answer, move on |

- Every session covers **new material**.
- Review takes at most 2 questions, about 5 minutes, with no retries.
- Claude goes deeper on any topic when the learner asks.
- If reviews or details start to take over, stop and adjust the plan.

## 3. How a session runs

1. **Agenda:** one line with sessions done, then a time-boxed plan of about 30 min:
   topic; what to watch (from–to) or read, with minutes; recap of the previous session
   (2 questions, 5 min); questions on the topic (4 questions, 10 min). Note the start time.
2. **Input:** read the notes or watch one short part of the video.
3. **Review:** the previous session and open flags, within the limit above.
4. **Recall:** close everything and say the main idea from memory.
5. **Questions:** one per message, with feedback after each answer.
6. **Close:** give the real time against the plan (measured, without breaks) and 1–3
   bullets with the weaknesses, decide whether to advance, write "Next up", save.

If the material explains something essential too briefly, prepare a one-page card (about 300
words, one example) to read right after the input. At most one per session, and its question
replaces another one.

If a core topic doesn't fit in about 35 minutes, split it into two sittings.

If the learner asks a question, answer it first and then go back to the session. If
they ask how much is left, give a number.

## 4. How questions are built: the ladder

Large questions hide which part is missing, so each one is split:

1. **Atomic steps:** one concept or one causal link per question.
2. **Chain step (last):** one question that joins the steps. It matters because it's
   possible to know every fact and still miss the reason that connects them.

Example, from economics: "Why do higher interest rates reduce inflation?"

- Step: "When the central bank raises its rate, what happens to the cost of a new
  bank loan? Answer: one word."
- Step: "When loans cost more, what happens to total household spending? Answer: one
  word."
- Chain: "higher central bank rate → … → lower inflation. Fill in the middle links.
  Answer: one line of arrows."

## 5. How questions are worded

A question is **unambiguous** (one reasonable reading), **specific** (one topic in a
named setting) and asks for a **short answer of a stated form**.

1. **One question, one answer.** No "and", no "also". Two facts are two questions.
2. **Name the full setting.** Component or case, moment, example, exact quantity. Each
   question stands alone: repeat the noun instead of writing "it" or "that".
3. **State the form of the answer** at the end: "one word", "a number", "one line of
   arrows", "one sentence with a because". Give the form, not the options, unless the
   question is a choice between named items.
4. **Ask about the concept, not the example.** The example only sets the scene.
5. **Ask for one kind of answer,** never "explain" or "describe":
   - Result: "What is the value of…?"
   - Mechanism: "Which process turns A into B?"
   - Cause: "Why does A happen? Answer: one sentence, because…"
6. **Remove double meanings.** Pin down words such as "change", "bigger", "output".

   | Vague | Pinned down |
   | --- | --- |
   | "Does the price change?" | "Is the price **paid by the buyer** higher after the tax?" |
   | "Is it faster?" | "Does it take fewer **seconds** for the same input?" |
   | "What does the heart do here?" | "Which chamber pumps blood into the aorta?" |

7. **In a chain step, give both ends** and ask only for the middle.
8. **Don't give away the answer** in the setting or in the hint.

**Before → after**

- Before: "What are the two stages of photosynthesis and what does each do?" (two
  questions, and "what does each do" is open)
- After:
  1. "Photosynthesis has two stages. What is the one that needs light directly called?
     Answer: its name."
  2. "Which two energy carriers does that stage supply to the next one? Answer: two
     names."
  3. Chain: "light → … → sugar. Fill in the middle links. Answer: one line of arrows."

**Check before sending**

- [ ] Only one thing asked?
- [ ] Setting, example and quantity named?
- [ ] Answer form stated at the end?
- [ ] Could a different kind of answer also be correct? If yes, narrow it.
- [ ] Any word with two meanings?

**If the learner replies "?"** the question was unclear. Rewrite it, don't score the
first answer, and log what was ambiguous so that it doesn't happen again.

## 6. Feedback and scoring

After each answer: what was right, **the one** thing missing, and the correct version
in brief.

- **✓** correct · **½** partly correct · **✗** wrong or missing
- Score only what was asked. If the target wasn't in the question, the question is at
  fault.
- Say plainly when an answer is wrong. Don't round up.
- If the same mistake returns, change the approach: a small numeric example, a picture,
  or the question seen from the opposite side.

## 7. When to move on

- **Advance:** the chain is ✓ and at most one step is below ✓.
- **Advance with a flag** (core topics only): anything less. Add a ⚠️ line to the next
  session. A flag is tested once, then removed whatever the result.
- **Repeat:** only for a core topic, and only if the learner agrees.

After every 10 sessions: a mixed re-test, core topics only, at most 5 questions.

If a topic is still unclear and the learner wants more, Claude writes a **short summary
(500 words at most)** aimed at the weak points. The learner asks questions about it, and
the summary is saved with the questions and answers.

## 8. Close and save

**Next up**, at the end of every session:

- what to read, by exact section
- what to watch, by topic (timestamps only if known, never invented)
- one optional extra source, for today's gap
- one question to guess before the next session

**Save:** tick the tracker, log answers and scores, update the flags, redraw the
progress clock if there is one, commit and push. Everything lives in files, so any
session, on desktop or mobile, can continue from there.

## 9. Schedule template

```markdown
# [Course]: schedule

**Goal:** [one sentence]
**Material:** [notes, videos, book]

## Progress Tracker

### Lecture 1: [title]
- [ ] S01 · [topic]
- [ ] S02 · [core topic] ★
- [ ] S03 · Synthesis

### Lecture 2: [title]
- [ ] S04 · [topic]

---

## S01 · [topic]
> ⚠️ Flag: [one question to re-test, core topics only]

**Read / watch:** [exact sections]

**Log (date):**
- Step a: [score, what was missing]
- Chain: [score]
- Unclear questions: [before → after]

**Gate:** [advance / advance with flag / repeat]

**Next up:** [read, watch, extra, question to guess]
```

**Progress clock:** `CME295/progress.py` in this repo draws a clock from a tracker in
this format. To use it for another course, copy it next to the new schedule and change
the schedule file name and the course name inside it.
