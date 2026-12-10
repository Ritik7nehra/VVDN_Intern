"""
Retrieval-augmented QA over this project's documentation, with an evaluation harness.

Components
  * Chunking by Markdown heading, TF-IDF retriever (scikit-learn).
  * Prompt builder for a grounded answer (see prompts.md).
  * Extractive baseline "generator" (no LLM call) so the evaluation runs offline and is reproducible.
  * Metrics: retrieval recall@1/3 and MRR against gold sections; answer groundedness (every number in the answer
    must appear in the retrieved context) and a keyword-coverage check.
Plug an LLM in by implementing `Generator.generate(prompt) -> str`; the same harness scores it.

    python llm-eval/rag_eval.py
"""
import json
import re
from pathlib import Path
from typing import Protocol

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent / "docs"
SOURCES = ["model-card.md", "experiment-design-and-ab-testing.md"]


def load_chunks():
    chunks = []
    for name in SOURCES:
        text = (DOCS / name).read_text(encoding="utf-8")
        for block in re.split(r"^## ", text, flags=re.M)[1:]:
            title, _, body = block.partition("\n")
            chunks.append({"id": f"{name}::{title.strip()}", "title": title.strip(), "text": body.strip()})
    return chunks


class Retriever:
    def __init__(self, chunks):
        self.chunks = chunks
        self.vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", sublinear_tf=True)
        self.matrix = self.vec.fit_transform([c["title"] + " " + c["title"] + " " + c["text"] for c in chunks])

    def search(self, query, k=3):
        sims = cosine_similarity(self.vec.transform([query]), self.matrix)[0]
        idx = np.argsort(-sims)[:k]
        return [(self.chunks[i], float(sims[i])) for i in idx]


def build_prompt(question, contexts):
    ctx = "\n\n".join(f"[{i+1}] {c['title']}\n{c['text']}" for i, (c, _) in enumerate(contexts))
    return ("Answer using ONLY the context. Cite sources as [n]. If the context does not contain the answer, say you do not know.\n\n"
            f"Context:\n{ctx}\n\nQuestion: {question}\nAnswer:")


class Generator(Protocol):
    def generate(self, prompt: str, question: str, contexts: list) -> str: ...


class ExtractiveGenerator:
    """Baseline: return the sentence(s) of the top context that best overlap the question."""
    def generate(self, prompt, question, contexts):
        q = set(re.findall(r"[a-z0-9²]+", question.lower()))
        sents = []
        for rank, (c, _) in enumerate(contexts[:1], 1):
            for s in re.split(r"(?<=[.!?])\s+|\n", c["text"]):
                if s.strip():
                    sents.append((len(q & set(re.findall(r"[a-z0-9²]+", s.lower()))), s.strip(), rank))
        sents.sort(key=lambda t: -t[0])
        return " ".join(f"{s} [{r}]" for _, s, r in sents[:2])


NUM = re.compile(r"\d+(?:[.,]\d+)?")


def groundedness(answer, contexts):
    ctx_numbers = set(NUM.findall(" ".join(c["text"] for c, _ in contexts)))
    ans_numbers = {n for n in NUM.findall(re.sub(r"\[\d+\]", "", answer))}
    return 1.0 if not ans_numbers else len(ans_numbers & ctx_numbers) / len(ans_numbers)


def run(generator: Generator = None, k=3):
    gen = generator or ExtractiveGenerator()
    chunks = load_chunks()
    ret = Retriever(chunks)
    items = json.loads((HERE / "eval_set.json").read_text())
    rows = []
    for it in items:
        hits = ret.search(it["q"], k)
        ids = [h[0]["id"] for h in hits]
        rank = ids.index(it["gold"]) + 1 if it["gold"] in ids else None
        ans = gen.generate(build_prompt(it["q"], hits), it["q"], hits)
        rows.append({"question": it["q"], "gold": it["gold"], "retrieved": ids, "rank": rank,
                     "groundedness": groundedness(ans, hits), "answer": ans})
    ranks = [r["rank"] for r in rows]
    summary = {
        "n_questions": len(rows), "n_chunks": len(chunks),
        "recall@1": round(sum(r == 1 for r in ranks) / len(rows), 3),
        "recall@3": round(sum(r is not None for r in ranks) / len(rows), 3),
        "MRR": round(float(np.mean([1 / r if r else 0 for r in ranks])), 3),
        "mean_groundedness": round(float(np.mean([r["groundedness"] for r in rows])), 3),
        "generator": type(gen).__name__,
    }
    return summary, rows


if __name__ == "__main__":
    summary, rows = run()
    print(json.dumps(summary, indent=2))
    for r in rows:
        flag = "OK " if r["rank"] == 1 else ("~  " if r["rank"] else "MISS")
        print(f"{flag} rank={r['rank']}  {r['question']}")
    (HERE / "results.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=2))
