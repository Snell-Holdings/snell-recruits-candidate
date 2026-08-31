"""Your pipeline. This file is a stub — the shape of the contract, nothing more.

``run_batch`` is what ``src/run.py`` calls, and it's handed the whole batch at
once on purpose: deciding what to do across threads (cluster the duplicates?
triage cheaply, then spend on the ones that need it?) is most of the interesting
work, and you can't do it one thread at a time.

Right now it abstains on everything. That's a legal run: it costs $0.00 and
scores 0. It's the honest floor — a system that does nothing beats a system that
guesses. Your job is to get above it without going below it, which is a more
interesting problem than it sounds.

Everything here is yours. Add modules, change the internals, ignore the helpers.
The only thing worth keeping is ``run_batch``'s signature and the shape of what
it returns.
"""

from __future__ import annotations

from collections.abc import Callable

from .docs import Chunk
from .llm_client import LLMClient

#: The five actions. Exactly one per thread.
ACTIONS = (
    "answer",              # a grounded reply, from the docs snapshot
    "escalate_human",      # needs a person, not an answer
    "escalate_contested",  # unresolved bug thread; summarise the conflict
    "close_resolved",      # the thread already contains its answer
    "abstain",             # answerable in principle, not from these docs
)


def decision(
    thread_id: str,
    action: str,
    answer: str | None = None,
    summary: str | None = None,
) -> dict:
    """One line of ``results.jsonl``.

    ``answer`` carries the reply on the ``answer`` lane. ``summary`` carries the
    conflict summary on the ``escalate_contested`` lane. Both stay ``None``
    where the action doesn't call for them.
    """
    return {"id": thread_id, "action": action, "answer": answer, "summary": summary}


def run_batch(
    threads: list[dict],
    client: LLMClient,
    docs: list[Chunk],
    log: Callable[[dict], None],
) -> list[dict]:
    """Process the batch. One ``decision`` per thread, in any order.

    Args:
        threads: ``[{"id", "title", "comments": [{"author", "body", "ts"}]}]``.
        client: two tiers, ``client.fast(prompt)`` and ``client.smart(prompt)``.
            Every call is charged, so the interesting question is which threads
            deserve which tier — and which deserve no call at all.
        docs: the snapshot, pre-chunked. ``src/docs.py`` has a keyword search
            over it if you want a starting point.
        log: call it with a dict, once per thread, to append a record to
            ``logs/``. The schema is yours to design — see the README.

    Returns:
        A list of ``decision`` dicts, one per thread.
    """
    results = []
    for thread in threads:
        # Replace this. Everything above is the contract; this is the placeholder.
        results.append(decision(thread["id"], "abstain"))
        log({"thread_id": thread["id"], "action": "abstain", "note": "stub"})
    return results
