# Retrieval and LLM Evaluation Harness

A small, honest demonstration of building an evaluation for a retrieval-augmented question-answering system over this project's documentation (model card and experiment design).

| Part | File |
|---|---|
| Retriever (heading chunks + TF-IDF), prompt builder, metrics | [`rag_eval.py`](rag_eval.py) |
| 12 questions with gold source sections | [`eval_set.json`](eval_set.json) |
| Prompt templates and judge rubric | [`prompts.md`](prompts.md) |
| Latest run | [`results.json`](results.json) |

## Results (extractive baseline, no LLM)
| Metric | Value |
|---|---|
| Recall@1 | 66.7% |
| Recall@3 | 83.3% |
| MRR | 0.72 |
| Mean groundedness (numbers in answer found in context) | 100% |

## Error analysis
Both complete misses come from vocabulary mismatch between the question and the heading: *"What should the model not be used for?"* vs the section **Out-of-scope use**, and *"Which feature matters most?"* vs **Drivers**. TF-IDF cannot bridge paraphrases. Next steps, in order: add an embedding retriever and compare on this same set; add query rewriting; extend the eval set with unanswerable and adversarial questions (see `prompts.md`).

## Scope and honesty
- No LLM API is called anywhere in this folder. The baseline generator is extractive so the harness is reproducible offline.
- The 12-question set is small; treat the numbers as a smoke test of the harness, not a benchmark.
- The eval set was written before looking at retrieval results and was **not** tuned afterwards.
- To score a real model, implement `Generator.generate(prompt, question, contexts)` and call `run(generator)`.
