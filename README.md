# Information Retrieval Metrics

A tool for comparing search runs against relevance judgments. The evaluation uses ranked results from a fictional community tool library.

![Project workflow](artifacts/workflow.png)

## How it works

1. Load ordered result IDs and 0–4 relevance grades from JSON. A grade above zero is a binary hit. An unjudged result contributes zero gain.
2. Compute precision, recall, F1, reciprocal rank, average precision, and normalized discounted cumulative gain at cutoff `k`. Precision divides by `k` even when a run is short. Average precision divides accumulated precision at each hit by the total number of judged relevant items.
3. Average each metric across the judged queries to produce macro precision, recall, F1, MRR, MAP, and mean nDCG. A missing run for a judged query contributes zero.

## Skills and technologies

| Skill or technology | Application | Evidence |
| --- | --- | --- |
| Search evaluation and graded judgments | Compute binary and graded ranking metrics and compare two runs | [Metric definitions in code](metrics.py), [fixture](fixture.json) |
| Macro aggregation and case analysis | Give each query equal weight and expose individual scores | [Run evaluator](metrics.py), [per-query scores](artifacts/results.json) |
| Input validation and edge cases | Handle no relevant results, missing runs, ties in relevance grades, and duplicate IDs | [Tests and checks](test_project.py) |
| Python CLI and unittest | Run the experiment and verify behavior | [Benchmark](benchmark.py), [tests](test_project.py) |
| Matplotlib, JSON, and FFmpeg | Produce figures, machine-readable evidence, and a silent walkthrough | [Media renderer](media.py), [output](artifacts/results.json), [video](artifacts/demo.mp4) |

## Benchmark results

The fixture contains five queries, including one with no judged relevant item.

| Run | Mean nDCG@3 |
| --- | ---: |
| Catalog baseline | 0.412 |
| Intent reranker | 0.791 |

If the only retrieved hit is at rank 2, `k=3`, and two documents are relevant, precision is `1/3`, recall is `1/2`, F1 is `0.4`, reciprocal rank is `1/2`, and AP is `(1/2)/2 = 0.25`. For nDCG, a grade `g` at rank `r` contributes `(2^g - 1) / log2(r + 1)` before normalization by the ideal list.

![Measured benchmark results](artifacts/results.png)

- [Full benchmark results and case-level evidence](artifacts/results.json)
- [Silent 15-second walkthrough](artifacts/demo.mp4)

## Run locally

The published run used Python 3.12 on an Apple M4 CPU. Example data is included.

```bash
git clone https://github.com/ping58972/information-retrieval-metrics.git
cd information-retrieval-metrics
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python benchmark.py
```

The benchmark writes JSON and PNG figures to `artifacts/`. Add `--video` to the benchmark command to rebuild the silent MP4 with FFmpeg.

Use the format in [fixture.json](fixture.json) to evaluate another input with `python benchmark.py --input path/to/runs.json --k 5 --output custom-results`.

## Scope and interpretation

The rankings are hand-authored to expose metric behavior. A query with no relevant item contributes zero for all six measures and remains in the macro average.

This portfolio adaptation was prepared with AI assistance. Its examples and measurements were produced for this repository.
