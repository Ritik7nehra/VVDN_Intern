# Prompt Design and LLM-as-Judge Rubric

> Templates used by `rag_eval.py`. No LLM was called to produce the reported numbers; these are the prompts a model-backed generator and judge would use.

## Grounded answer prompt
```
Answer using ONLY the context. Cite sources as [n]. If the context does not contain the answer, say you do not know.

Context:
[1] <section title>
<section text>
...

Question: <question>
Answer:
```
**Design choices:** closed-book instruction to curb hallucination; explicit "say you do not know" path; numbered citations so claims can be traced; titles included in the context because headings carry retrieval signal.

## Judge rubric (for an LLM or human grader; score each 0/1)
| Criterion | Pass when |
|---|---|
| Correctness | Answer matches the gold section's facts |
| Groundedness | Every claim, especially every number, is supported by the cited context |
| Completeness | Covers what the question asks, no more |
| Abstention | Says "I do not know" when the context lacks the answer |
| Citation | Cites the right source number |

## Adversarial cases to add
Questions whose answers are not in the documents (should abstain); questions with a near-miss number; instructions embedded in a retrieved chunk (prompt-injection check).
