"""Reproduce baseline statistical diagnostics."""

from pathlib import Path

from inference import analyze
from panel import panel


ROOT = Path(__file__).resolve().parent

OUTPUT = ROOT / "results" / "data"


def generate(folder=OUTPUT):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)

    results = analyze(
        panel(seed=42),
        lag=6,
        split=120
    )

    paths = []

    for key,frame in results.items():
        path = folder / f"diagnostic_{key}.csv"

        frame.to_csv(
            path,
            index=False,
            float_format="%.12g"
        )

        paths.append(path)

    return paths


if __name__ == "__main__":
    for path in generate():
        print(path.relative_to(ROOT))
