# Day 8 – Chunking Strategy Comparison

## Dataset
- Total PDFs: 3
- Total pages extracted: 252
- Test questions: 10

## Results

| Metric | Fixed-size | Heading-based |
|---|---:|---:|
| Total chunks | 622 | 343 |
| Average chunk size | 738.03 | 1133.19 |
| Initial Hit Rate@3 | 90% | 90% |

## Observations
- Fixed-size chunking generated more, smaller chunks.
- Heading-based chunking generated fewer, larger chunks.
- Both strategies achieved the same initial Hit Rate@3.
- Retrieval used keyword overlap.
- Results require stricter relevance verification for an accurate hit rate.

## Conclusion
Both chunking strategies were implemented and evaluated
using the same 10 questions. Fixed-size chunking produced
smaller chunks, while heading-based chunking produced
larger chunks. Both achieved an initial Hit Rate@3 of 90%.