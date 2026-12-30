"""Compare ranked runs for a community tool-lending catalog."""
import argparse
import json
from pathlib import Path

from media import bar_chart, publish
from metrics import compare_run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path(__file__).with_name("fixture.json"))
    parser.add_argument("--output", type=Path, default=Path(__file__).parent / "artifacts")
    parser.add_argument("--k", type=int, default=3)
    parser.add_argument("--video", action="store_true")
    options = parser.parse_args()
    data = json.loads(options.input.read_text(encoding="utf-8"))
    runs = {name: compare_run(rankings, data["judgments"], options.k)
            for name, rankings in data["runs"].items()}
    if not runs:
        parser.error("input needs at least one run")
    values = {name: result["macro"]["ndcg"] for name, result in runs.items()}
    publish(
        {"summary": {"queries": len(data["judgments"]), "cutoff": options.k,
                     "macro_ndcg": values}, "runs": runs},
        "Information retrieval metrics",
        [("Ranked runs", "Load ordered result IDs for each search."),
         ("Relevance labels", "Score binary hits and discounted graded gains."),
         ("Compare runs", "Average each metric over the judged query set.")],
        f"Mean nDCG at rank {options.k}",
        lambda ax: bar_chart(ax, values, xlabel=f"Macro nDCG@{options.k}", maximum=1),
        "The same documents can earn different scores when their order changes. Inspect per-query results to find the changes.",
        make_video=options.video, directory=options.output,
    )


if __name__ == "__main__":
    main()
