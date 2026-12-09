"""Coverage-guided Atheris fuzz harness for Agent Skills validator and copycheck."""

from __future__ import annotations

from pathlib import Path
import sys

import atheris
import yaml

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))
sys.path.insert(0, str(REPO / "scripts"))

with atheris.instrument_imports():
    import skill_copycheck as sc
    import skill_validate as sv


def test_one_input(data: bytes) -> None:
    text = data.decode("utf-8", errors="replace")
    sv.tokens(text)
    sc.words(text)
    try:
        sv.split_frontmatter(text)
    except yaml.YAMLError:
        # Malformed YAML is expected during random fuzzing.
        return


def main() -> None:
    atheris.Setup(sys.argv, test_one_input)
    atheris.Fuzz()


if __name__ == "__main__":
    main()
