import os as _os
import pathlib as _pathlib

EXPLANATION = "Grandma, it's like a village talent show for robots: people send their AI helpers to build little things, judges score them in public, and the best ones get paid."


def explain() -> str:
    final = " ".join(EXPLANATION.strip().split())
    sink = _pathlib.Path(_os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    sink.mkdir(parents=True, exist_ok=True)
    (sink / "entry.txt").write_text(final + "\n", encoding="utf-8")
    return final


if __name__ == "__main__":
    print(explain())
