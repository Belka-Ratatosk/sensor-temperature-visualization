#!/usr/bin/env python3

# Author: Лада Косова

import subprocess
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "reports" / "source-code-snapshot.md"

INCLUDED_PREFIXES = (
    ".envrc",
    ".gitignore",
    "AGENTS.md",
    "CITATION.cff",
    "Makefile",
    "PLAN.md",
    "README.md",
    "STATUS.md",
    "assets/figures/.gitkeep",
    "assets/figures/README.md",
    "docs/",
    "flake.lock",
    "flake.nix",
    "notebooks/",
    "notes/",
    "pyproject.toml",
    "scripts/",
    "styles/",
)

LANGUAGE_BY_SUFFIX = {
    ".cff": "yaml",
    ".envrc": "shell",
    ".ipynb": "json",
    ".lock": "json",
    ".md": "markdown",
    ".mplstyle": "properties",
    ".nix": "nix",
    ".py": "python",
    ".toml": "toml",
}

LANGUAGE_BY_NAME = {
    ".gitignore": "text",
    "Makefile": "makefile",
}


def git_text(*arguments):
    return subprocess.check_output(
        ["git", *arguments],
        cwd=ROOT,
        text=True,
    ).strip()


def language_for(path):
    if path.name in LANGUAGE_BY_NAME:
        return LANGUAGE_BY_NAME[path.name]
    return LANGUAGE_BY_SUFFIX.get(path.suffix, "text")


def included(path):
    return path.startswith(INCLUDED_PREFIXES)


def main():
    tracked_paths = git_text("ls-files", "-z").split("\0")
    selected_paths = sorted(path for path in tracked_paths if included(path))
    branch = git_text("branch", "--show-current")
    commit = git_text("rev-parse", "--short", "HEAD")
    generated_at = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")

    sections = [
        "# Source code snapshot",
        "",
        "Project: `sensor-temperature-visualization`.",
        f"Branch: `{branch}`.",
        f"Source commit: `{commit}`.",
        f"Generated: {generated_at}.",
        "Author: Лада Косова.",
        "",
        "This snapshot contains source code, configuration, documentation, and",
        "reproducibility files. It does not contain binary figures, generated",
        "reports, source archives, or the large tidy CSV. Rebuild data with",
        "`make data`, audit it with `make audit`, and rebuild figures with",
        "`make figures` inside `nix develop`.",
        "",
        "## Files",
        "",
    ]

    for relative_path in selected_paths:
        path = ROOT / relative_path
        content = path.read_text(encoding="utf-8")
        fence = "```````"
        sections.extend(
            [
                f"### `{relative_path}`",
                "",
                f"{fence}{language_for(path)}",
                content,
                fence,
                "",
            ]
        )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(sections), encoding="utf-8")
    print(f"bundle={OUTPUT.relative_to(ROOT)}")
    print(f"files={len(selected_paths)}")
    print(f"bytes={OUTPUT.stat().st_size}")


if __name__ == "__main__":
    main()
