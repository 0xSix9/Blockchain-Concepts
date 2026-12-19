#!/usr/bin/env python3
"""Generate the concept map and contents list in the root README.

Scans numbered section folders (``01-...``, ``02-...``, ...) for lesson
folders containing a ``README.md`` and rewrites the regions between the
CONCEPT-MAP and CONTENTS markers in the root ``README.md``:

    <!-- CONCEPT-MAP:START --> ... <!-- CONCEPT-MAP:END -->
    <!-- CONTENTS:START --> ... <!-- CONTENTS:END -->

Standard library only. Run from the repository root:

    python3 scripts/generate_concept_map.py           # update README.md
    python3 scripts/generate_concept_map.py --check   # exit 1 if stale
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

CONCEPT_START = "<!-- CONCEPT-MAP:START -->"
CONCEPT_END = "<!-- CONCEPT-MAP:END -->"
CONTENTS_START = "<!-- CONTENTS:START -->"
CONTENTS_END = "<!-- CONTENTS:END -->"

EXCLUDED_DIRS = {"assets", "scripts", "tests", "node_modules", "__pycache__"}
NUMBERED = re.compile(r"^(\d+)[-_ ]+(.*)$")
ACRONYMS = {
    "evm": "EVM", "dlt": "DLT", "ecdsa": "ECDSA", "eip": "EIP",
    "erc": "ERC", "pow": "PoW", "pos": "PoS", "ipfs": "IPFS",
    "nft": "NFT", "defi": "DeFi", "dao": "DAO", "api": "API",
}


@dataclass
class Node:
    name: str                       # folder name, e.g. "01-blockchain"
    path: str                       # repo-relative posix path of the folder
    title: str
    number: str | None = None       # numeric prefix, e.g. "01"
    children: list["Node"] = field(default_factory=list)

    @property
    def node_id(self) -> str:
        digest = hashlib.sha1(self.path.encode("utf-8")).hexdigest()[:10]
        return f"n_{digest}"

    @property
    def readme_path(self) -> str:
        return f"{self.path}/README.md"


def sort_key(name: str) -> tuple[int, str]:
    match = NUMBERED.match(name)
    if match:
        return (int(match.group(1)), name.lower())
    return (10**9, name.lower())


def humanize(name: str) -> str:
    """Turn '03-ethereum-execution' into 'Ethereum execution'."""
    match = NUMBERED.match(name)
    text = match.group(2) if match else name
    words = [w for w in re.split(r"[-_ ]+", text) if w]
    if not words:
        return name
    out = []
    for i, word in enumerate(words):
        lower = word.lower()
        if lower in ACRONYMS:
            out.append(ACRONYMS[lower])
        elif i == 0:
            out.append(word[:1].upper() + word[1:])
        else:
            out.append(word)
    return " ".join(out)


def clean_title(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)   # links
    text = re.sub(r"[*_`~]", "", text)                      # emphasis/code
    text = re.sub(r"<[^>]+>", "", text)                     # html tags
    return re.sub(r"\s+", " ", text).strip(" #")


def lesson_title(readme: Path, folder_name: str) -> str:
    """First H1 in the lesson README, else first H2, else humanized name.

    Many lessons in this repository use an H2 as their title, so H2 is a
    deliberate fallback before the folder name.
    """
    try:
        lines = readme.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return humanize(folder_name)
    h2_title = None
    in_fence = False
    for line in lines:
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = re.match(r"^(#{1,2})\s+(.+?)\s*$", line)
        if not match:
            continue
        title = clean_title(match.group(2))
        if not title:
            continue
        if match.group(1) == "#":
            return title
        if h2_title is None:
            h2_title = title
    return h2_title or humanize(folder_name)


def collect_lessons(directory: Path, root: Path, into: list[Node]) -> None:
    """Append lesson nodes found under *directory* to *into*.

    A lesson is a folder containing README.md. Folders without one are
    treated as grouping folders and searched through, so sub-lessons nest
    under their parent lesson by directory structure.
    """
    try:
        entries = sorted(
            (p for p in directory.iterdir() if p.is_dir()),
            key=lambda p: sort_key(p.name),
        )
    except OSError:
        return
    for entry in entries:
        if entry.name in EXCLUDED_DIRS or entry.name.startswith("."):
            continue
        readme = entry / "README.md"
        if readme.is_file():
            match = NUMBERED.match(entry.name)
            node = Node(
                name=entry.name,
                path=entry.relative_to(root).as_posix(),
                title=lesson_title(readme, entry.name),
                number=match.group(1) if match else None,
            )
            into.append(node)
            collect_lessons(entry, root, node.children)
        else:
            collect_lessons(entry, root, into)


def scan(root: Path) -> list[Node]:
    """Return section nodes (numbered top-level folders) with lessons."""
    sections = []
    entries = sorted(
        (p for p in root.iterdir() if p.is_dir() and NUMBERED.match(p.name)),
        key=lambda p: sort_key(p.name),
    )
    for entry in entries:
        if entry.name in EXCLUDED_DIRS or entry.name.startswith("."):
            continue
        match = NUMBERED.match(entry.name)
        section = Node(
            name=entry.name,
            path=entry.relative_to(root).as_posix(),
            title=humanize(entry.name),
            number=match.group(1) if match else None,
        )
        collect_lessons(entry, root, section.children)
        sections.append(section)
    return sections


REPO_BLOB_URL = "https://github.com/0xSix9/Blockchain-Concepts/blob/main"


def diagram_label(text: str) -> str:
    """Shorten long lesson titles for the diagram only.

    Drops subtitles after a colon or em dash and caps the length so nodes
    stay compact; the Contents list keeps the full title.
    """
    label = text
    for separator in (":", " — ", " – "):
        if separator in label and len(label) > 34:
            label = label.split(separator)[0].strip()
            break
    if len(label) > 42:
        label = label[:41].rstrip() + "…"
    return label


def mermaid_label(text: str) -> str:
    entities = {
        '"': "#quot;", "[": "#91;", "]": "#93;", "(": "#40;", ")": "#41;",
        "{": "#123;", "}": "#125;", "|": "#124;", ";": "#59;",
        "<": "#60;", ">": "#62;", "`": "#96;",
    }
    return "".join(entities.get(ch, ch) for ch in text)


def render_diagram(sections: list[Node]) -> str:
    lines = [
        "```mermaid",
        "flowchart LR",
        '    root["Blockchain Concepts"]:::root',
    ]
    edges: list[str] = []
    clicks: list[str] = []

    def walk(node: Node, parent_id: str, css_class: str) -> None:
        label = node.title
        if css_class == "section" and node.number:
            label = f"{node.number} · {label}"
        elif css_class == "lesson":
            label = diagram_label(label)
        lines.append(f'    {node.node_id}["{mermaid_label(label)}"]:::{css_class}')
        edges.append(f"    {parent_id} --> {node.node_id}")
        if css_class == "lesson":
            # GitHub's Mermaid renderer ignores relative click links, so
            # use the absolute blob URL for the lesson README.
            clicks.append(
                f'    click {node.node_id} "{REPO_BLOB_URL}/{node.readme_path}"'
            )
        for child in node.children:
            walk(child, node.node_id, "lesson")

    for section in sections:
        walk(section, "root", "section")

    lines.extend(edges)
    lines.extend(clicks)
    lines.extend([
        "    classDef root fill:#0b3d2e,stroke:#35c98a,stroke-width:2px,color:#ffffff",
        "    classDef section fill:#14532d,stroke:#35c98a,color:#ffffff",
        "    classDef lesson fill:#e7f6ee,stroke:#35c98a,color:#0b3d2e",
        "```",
    ])
    return "\n".join(lines)


def render_contents(sections: list[Node]) -> str:
    blocks = []
    for section in sections:
        heading = f"### {section.number} · {section.title}" if section.number \
            else f"### {section.title}"
        lines = [heading, ""]

        def walk(node: Node, depth: int) -> None:
            label = node.title
            if depth == 0 and node.number:
                label = f"{node.number} · {label}"
            label = label.replace("[", "\\[").replace("]", "\\]")
            lines.append(f"{'  ' * depth}- [{label}]({node.readme_path})")
            for child in node.children:
                walk(child, depth + 1)

        for lesson in section.children:
            walk(lesson, 0)
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks)


def replace_region(text: str, start: str, end: str, body: str) -> str | None:
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    if not pattern.search(text):
        return None
    return pattern.sub(lambda _: f"{start}\n\n{body}\n\n{end}", text, count=1)


def update_readme(text: str, sections: list[Node]) -> str:
    diagram = render_diagram(sections)
    contents = render_contents(sections)

    updated = replace_region(text, CONCEPT_START, CONCEPT_END, diagram)
    if updated is None:
        block = f"## Concept Map\n\n{CONCEPT_START}\n\n{diagram}\n\n{CONCEPT_END}\n\n"
        match = re.search(r"^## Contents\s*$", text, re.MULTILINE)
        if match:
            updated = text[:match.start()] + block + text[match.start():]
        else:
            updated = text.rstrip("\n") + "\n\n" + block
    text = updated

    updated = replace_region(text, CONTENTS_START, CONTENTS_END, contents)
    if updated is None:
        block = f"## Contents\n\n{CONTENTS_START}\n\n{contents}\n\n{CONTENTS_END}\n"
        match = re.search(r"^## Contents\s*$", text, re.MULTILINE)
        if match:
            rest = text[match.end():]
            next_heading = re.search(r"^## ", rest, re.MULTILINE)
            tail = rest[next_heading.start():] if next_heading else ""
            updated = text[:match.start()] + block + ("\n" + tail if tail else "")
        else:
            updated = text.rstrip("\n") + "\n\n" + block
    text = updated

    return text.rstrip("\n") + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="exit 1 if README.md is out of date")
    parser.add_argument("--root", type=Path, default=None,
                        help="repository root (default: parent of scripts/)")
    args = parser.parse_args(argv)

    if args.root is not None:
        root = args.root.resolve()
    else:
        script_dir = Path(__file__).resolve().parent
        root = script_dir.parent if script_dir.name == "scripts" else Path.cwd()

    readme = root / "README.md"
    if not readme.is_file():
        print(f"error: {readme} not found", file=sys.stderr)
        return 2

    sections = scan(root)
    current = readme.read_text(encoding="utf-8")
    updated = update_readme(current, sections)

    if args.check:
        if updated != current:
            print("README.md concept map/contents are out of date; "
                  "run: python3 scripts/generate_concept_map.py")
            return 1
        print("README.md is up to date.")
        return 0

    if updated != current:
        readme.write_text(updated, encoding="utf-8")
        lessons = sum(1 for s in sections for _ in _walk(s))
        print(f"Updated README.md: {len(sections)} sections, {lessons} lessons.")
    else:
        print("README.md already up to date.")
    return 0


def _walk(node: Node):
    for child in node.children:
        yield child
        yield from _walk(child)


if __name__ == "__main__":
    raise SystemExit(main())
