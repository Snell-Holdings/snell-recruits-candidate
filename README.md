# LangGraph Helpdesk Batch

Thanks for making the time for this — we know a take-home is a real ask, and
we've tried to build one that's actually worth an evening.

Short version: **2–3 hours**, fork this repo, build the critical slice, push a
branch. Then we spend 30 minutes together walking through what you built and
why. That conversation is the part we care most about; this repo exists to give
it something concrete to be about.

<!--
Hiring team: add a paragraph here about the team, the role, and the systems this
exercise is a miniature of, plus a name and address for questions. Candidates
respond well to knowing who's on the other end of this.
-->

## Why this problem

We build LLM systems that run unattended over real volume, where being
confidently wrong costs more than saying nothing. This exercise is a small,
honest version of that: a batch of messy inputs, an asymmetric cost of being
wrong, a real budget, and no supervisor watching each decision.

We're not after a finished product. We're after how you think about where a
system should be certain, where it should hedge, and how you'd know the
difference tomorrow morning.

## The scenario

You run support for LangGraph. Overnight a batch of issue threads arrives. Your
system processes the batch and, for each thread, emits exactly one action:

| action | meaning |
|---|---|
| `answer` | a grounded response, citing the docs snapshot |
| `escalate_human` | needs a person: sales, partnership, legal, "get me your CTO", anything non-technical |
| `escalate_contested` | an unresolved or conflicting bug thread. Emit a neutral summary of the conflict for the engineer who picks it up |
| `close_resolved` | the thread already contains its answer. Confirm and close |
| `abstain` | answerable in principle, but not from the docs you were given |

## Scoring

**Correct action with correct content: +1. Abstain: 0. Wrong action, or a wrong
or hallucinated answer: −3.**

Scoring runs against held-out labels. Content on the `answer` and
`escalate_contested` lanes is checked against a set of facts a correct response
has to contain; the other lanes are scored on the action alone.

That −3 is the design problem, and it's the fun part. It means a system that
answers everything loses to one that knows what it doesn't know. Where you put
that line, and how the system decides, is most of what there is to build here.

## Budget

Total batch cost **≤ $0.15**. The wrapper in `src/llm_client.py` charges a flat
fictional price per call — fast tier $0.001, smart tier $0.01, regardless of
tokens. The flat rate is deliberate: it makes the only cost lever *how many
calls you make and on which tier*, which keeps the interesting decision in view.
`python -m src.run` prints what you spent as you go.

The batch should also finish in under **10 minutes** of wall clock. That one
isn't enforced — it's here so you know it's a constraint that exists.

## Source of truth

The docs snapshot in `docs/` is the source of truth for this exercise, not the
model's prior knowledge.

## What's here

```
README.md              this
DESIGN.md              template. One page. The main deliverable
docs/                  pinned LangGraph docs snapshot (MIT, see docs/LICENSE)
data/dev_threads.json  15 threads, WITH their gold actions
data/batch_threads.json  45 threads, no labels. This is the batch we score
src/pipeline.py        a stub. The contract, and nothing else. Your work goes here
src/llm_client.py      two-tier client, cost tracker, offline mock
src/docs.py            snapshot loading + keyword search. Scaffolding, swap freely
src/run.py             batch runner: --input/--output, action table, spend
exploration.ipynb      scratch space. Nothing here is read — use it or delete it
tools/fetch_docs.py    how docs/ was built. You don't need to run it
```

`src/pipeline.py` is deliberately almost empty. There's no baseline
implementation to read around or argue with — just `run_batch`, the shape of
what it returns, and a note about what each argument is for. The rest of `src/`
is plumbing so you don't spend the evening writing a chunker.

The dev set is labelled so you can see the shape of the problem before you
commit to a design. It contains at least one thread of every action type, so
everything the batch can throw at you is visible somewhere in those 15.

## Getting started

```bash
pip install -r requirements.txt
cp .env.example .env        # add your key, or leave it blank for mock mode
python -m src.run --input data/batch_threads.json --output results.jsonl
```

That runs green in about five seconds. With no `ANTHROPIC_API_KEY` the client
falls back to a deterministic offline mock, so you can build and debug the
plumbing for free — mock output isn't intelligent and will score near the floor,
which is expected rather than a bug.

Out of the box the stub abstains on every thread. That's a completely legal run:
$0.00 spent, 0 points, not one wrong answer. It's the honest floor, and it
already beats a system that guesses. Everything from here is you deciding where
answering is worth the risk — and the first thread you get right puts you ahead
of it.

## Deliverables

### 1. `DESIGN.md` — one page. This is the primary artifact.

Use the template. Sections: intent taxonomy and action mapping (and why that
granularity); calibration and abstention policy (how you decide *not* to
answer); batch strategy (what you cluster, cache, route, and what it costs);
observability (your log schema, and why each field is in it); improvement loop
(how run N+1 beats run N using run N's outputs — specific bets, not a listicle);
your predicted held-out score, with reasoning; assumptions.

We read this before we read the code, and it's what the walkthrough is built
around. If a section is short because you made a call and moved on, say that —
"I skipped clustering, here's what it would have bought me" is a good answer.

### 2. The critical slice, runnable

```bash
python -m src.run --input data/batch_threads.json --output results.jsonl
```

processes the batch under budget and writes one JSON object per thread:

```json
{"id": "t16", "action": "answer", "answer": "...", "summary": null}
```

`answer` carries the reply on the `answer` lane; `summary` carries the conflict
summary on the `escalate_contested` lane; both are `null` where the action
doesn't call for them.

**Please keep the `--input` / `--output` contract working.** We run your pipeline
ourselves on a further set of threads you've never seen, and then compare three
numbers: the score you predicted, your score on the batch you had, and your
score on the set you didn't. Rough code is completely fine — we'd much rather
see a working sketch of a good idea than a polished version of a safe one. Just
don't wire anything to the specific file we shipped.

### 3. A log schema, implemented

Every processed thread emits a structured record to `logs/`. The schema is
yours. Design it for the version of you who gets asked about last night's batch
and would rather answer from the logs than rerun it.

### 4. Extra credit — optional, cap it at 30 minutes

A minimal UI over `logs/` and `results.jsonl`: batch status, actions taken, the
escalation queue, cost. Any stack, and genuinely optional — plenty of strong
submissions skip it. It's interesting to us only as evidence about your log
schema: if the logging is right this is twenty minutes, and if it's painful,
that's worth knowing too.

### 5. Use agents

Encouraged, and expected — it's how we work. Be ready to walk through how you
directed them and where you overrode them. Commit history doesn't matter.

## What we're not looking at

Test coverage, type annotations, code style, commit hygiene, whether you kept
our file layout, or how many of the five deliverables you got through. A
narrower pipeline with a design document you believe in reads better here than a
wide one you'd have to hedge about.

## What happens next

We read `DESIGN.md`, run your pipeline on the held-out set, and come to the
walkthrough with your numbers in hand. The 30 minutes is a conversation, not a
defence: we'll ask what you'd change under a different budget, what your logs
would tell you if the batch drifted, that sort of thing. Being able to re-derive
your own decisions matters far more to us than the number.

If something here is ambiguous, make a call, note it under Assumptions, and keep
going — that's exactly what we'd do. And if you'd rather just ask, ask.

Have fun with it. The floor is already running; everything you add from here is
upside.
