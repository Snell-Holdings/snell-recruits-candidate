"""Loading and searching the docs snapshot.

Scaffolding, not a design statement. Chunking a markdown tree and doing keyword
overlap is an evening you shouldn't have to spend, so it's here. Swap any of it
out the moment you have a better idea — embeddings, BM25, a different chunk
boundary, whatever the design calls for.
"""

from __future__ import annotations

import math
import pathlib
import re
from collections.abc import Iterable
from dataclasses import dataclass

MAX_CHUNK_CHARS = 3500
TOKEN = re.compile(r"[a-z_][a-z0-9_]{2,}")

# Words too common in this corpus to carry any signal.
STOPWORDS = frozenset(
    """a an and are as at be but by can do does for from get got has have how i
    if in into is it its me my no not of on or our so than that the their them
    then there these they this to up us use used using want was we what when
    where which who why will with would you your
    langgraph graph node nodes state""".split()
)


@dataclass(frozen=True)
class Chunk:
    """One retrievable slice of the snapshot."""

    path: str
    heading: str
    text: str

    @property
    def citation(self) -> str:
        return f"{self.path}#{self.heading}" if self.heading else self.path


def tokenize(text: str) -> list[str]:
    return [t for t in TOKEN.findall(text.lower()) if t not in STOPWORDS]


def load_docs(docs_dir: pathlib.Path) -> list[Chunk]:
    """Split every markdown page in the snapshot on its H2 headings."""
    chunks: list[Chunk] = []
    for path in sorted(docs_dir.rglob("*.md")):
        rel = str(path.relative_to(docs_dir))
        heading = ""
        buf: list[str] = []

        def flush() -> None:
            body = "\n".join(buf).strip()
            if not body:
                return
            for i in range(0, len(body), MAX_CHUNK_CHARS):
                chunks.append(Chunk(rel, heading, body[i : i + MAX_CHUNK_CHARS]))

        for line in path.read_text(encoding="utf-8").split("\n"):
            if line.startswith("## "):
                flush()
                heading = line[3:].strip()
                buf = [line]
            else:
                buf.append(line)
        flush()
    return chunks


def keyword_search(query: str, chunks: Iterable[Chunk], k: int = 3) -> list[Chunk]:
    """Keyword overlap, length-normalised. About as simple as search gets.

    Good enough to get a first answer out; not good enough to be the last word
    on retrieval. Worth measuring before you trust it.
    """
    wanted = set(tokenize(query))
    scored: list[tuple[float, int, Chunk]] = []
    for i, chunk in enumerate(chunks):
        tokens = tokenize(chunk.text)
        if not tokens:
            continue
        hits = sum(1 for t in tokens if t in wanted)
        if not hits:
            continue
        scored.append((hits / math.log(len(tokens) + 10), i, chunk))
    scored.sort(key=lambda s: (-s[0], s[1]))
    return [chunk for _, _, chunk in scored[:k]]


def thread_text(thread: dict) -> str:
    """Flatten a thread into one searchable / promptable string."""
    parts = [thread["title"]]
    parts += [f"{c['author']}: {c['body']}" for c in thread["comments"]]
    return "\n\n".join(parts)
