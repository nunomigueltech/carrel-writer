#!/usr/bin/env python3
"""Manage a repo's intents/ folder: scaffold it, change intent status, keep the index in sync."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

OPEN_STATUSES = ("in-progress", "blocked", "pending")
CLOSED_STATUSES = ("done", "dropped")
REQUIRED_FIELDS = ("status", "updated", "owner", "area")
MAX_QUEUED_INTENTS = 5

STANZA_START = "<!-- intents:start -->"
STANZA_END = "<!-- intents:end -->"
INDEX_START = "<!-- intents:index:start -->"
INDEX_END = "<!-- intents:index:end -->"

INSTRUCTIONS_STANZA = f"""{STANZA_START}
## Intents

Work that is not implemented yet is tracked in `intents/`, one file per intent (`intents/NNN-slug.md`). Open intents sit in `intents/`, done and dropped ones in `intents/archive/`. `intents/README.md` holds the Up next queue and the index.

- If you notice work you are not doing now, file an intent instead of leaving it in chat or a code comment. First check whether an open intent can take it.
- Before starting any work, check `intents/` for an intent that already covers it.
- Refer to an intent by number ("intent 015"), never by file path.
- A done or dropped intent stays closed: work on top of it goes in a new intent that names the old one. Never delete or renumber an intent.
- Use the `intents` skill to create, start, block, finish, drop or re-index intents. Do not edit the generated index tables by hand.
{STANZA_END}
"""

INDEX_FILE_TEMPLATE = f"""# Intents

Tracked work. Open intents live in this folder; done and dropped intents live in `archive/`.

## Up next

The queue, in order (at most {MAX_QUEUED_INTENTS}). Pick up from the top. This table is written by hand; reorder it only when the owner asks.

| Order | # | Title | Why it's here |
|-------|---|-------|---------------|

{INDEX_START}
{INDEX_END}
"""

INTENT_TEMPLATE = """---
status: pending
updated: {today}
owner: ""
area: {area}
---

# {title}

## Goal
What this achieves and why.

## Scope
What is included. What is explicitly left out.

## Acceptance criteria
- [ ] Checkable outcomes.

## Notes
Decisions, links, open questions, blockers.
"""


class IntentsError(Exception):
    """A problem the user can fix; printed without a traceback."""


@dataclass(frozen=True)
class Intent:
    path: Path
    number: str
    title: str
    fields: dict[str, str]

    @property
    def status(self) -> str:
        return self.fields.get("status", "")

    @property
    def updated(self) -> str:
        return self.fields.get("updated", "")

    @property
    def is_archived(self) -> bool:
        return self.path.parent.name == "archive"


# --- reading -----------------------------------------------------------------


def find_repo_root() -> Path:
    git = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True
    )
    return Path(git.stdout.strip()) if git.returncode == 0 else Path.cwd()


def parse_frontmatter(text: str) -> dict[str, str]:
    frontmatter = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not frontmatter:
        return {}
    fields = {}
    for line in frontmatter.group(1).splitlines():
        key, separator, value = line.partition(":")
        if separator:
            fields[key.strip()] = value.split(" #")[0].strip().strip("\"'")
    return fields


def read_intent(path: Path) -> Intent:
    text = path.read_text()
    heading = re.search(r"^# (.+)$", text, re.MULTILINE)
    return Intent(
        path=path,
        number=path.name[:3],
        title=heading.group(1).strip() if heading else path.stem,
        fields=parse_frontmatter(text),
    )


def load_intents(root: Path) -> list[Intent]:
    folder = root / "intents"
    paths = [*folder.glob("[0-9][0-9][0-9]-*.md"), *folder.glob("archive/[0-9][0-9][0-9]-*.md")]
    return sorted((read_intent(path) for path in paths), key=lambda intent: intent.number)


def find_intent(root: Path, number: str) -> Intent:
    padded_number = number.zfill(3)
    for intent in load_intents(root):
        if intent.number == padded_number:
            return intent
    raise IntentsError(f"No intent {padded_number} in {root / 'intents'}")


def read_index_file(root: Path) -> str:
    index_path = root / "intents" / "README.md"
    if not index_path.exists():
        raise IntentsError(f"{index_path} is missing. Run `intents.py init` first.")
    return index_path.read_text()


def find_queued_numbers(index_text: str) -> list[str]:
    queue = re.search(r"^## Up next\n(.*?)(?=^## |^<!-- intents:index:start)", index_text, re.MULTILINE | re.DOTALL)
    return re.findall(r"\[(\d{3})\]", queue.group(1)) if queue else []


# --- index -------------------------------------------------------------------


def render_table(headers: list[str], rows: list[list[str]]) -> str:
    if not rows:
        return "None.\n"
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(cell.replace("|", "\\|") for cell in row) + " |" for row in rows]
    return "\n".join(lines) + "\n"


def link_to(intent: Intent) -> str:
    folder = "archive/" if intent.is_archived else ""
    return f"[{intent.number}]({folder}{intent.path.name})"


def render_index(intents: list[Intent], queued_numbers: list[str]) -> str:
    backlog = [intent for intent in intents if intent.status in OPEN_STATUSES and intent.number not in queued_numbers]
    closed = sorted(
        (intent for intent in intents if intent.status in CLOSED_STATUSES),
        key=lambda closed_intent: (closed_intent.updated, closed_intent.number),
        reverse=True,
    )
    sections = ["## Open\n\nGenerated by the `intents` skill. Every open intent that is not in Up next.\n"]
    for status, heading in zip(OPEN_STATUSES, ("In progress", "Blocked", "Pending")):
        rows = [
            [link_to(intent), intent.title, intent.fields.get("area", ""), intent.fields.get("owner", ""), intent.updated]
            for intent in backlog
            if intent.status == status
        ]
        sections.append(f"### {heading}\n\n" + render_table(["#", "Title", "Area", "Owner", "Updated"], rows))
    archive_rows = [[link_to(intent), intent.title, intent.fields.get("area", ""), intent.status, intent.updated] for intent in closed]
    sections.append(
        "## Archive\n\nDone and dropped intents, newest first. Their numbers stay reserved.\n\n"
        + render_table(["#", "Title", "Area", "Status", "Updated"], archive_rows)
    )
    return "\n".join(sections)


def replace_marked_block(text: str, start: str, end: str, block: str) -> str:
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    return pattern.sub(lambda _: f"{start}\n{block}{end}", text, count=1)


def build_index_file(root: Path) -> str:
    index_text = read_index_file(root)
    if INDEX_START not in index_text or INDEX_END not in index_text:
        raise IntentsError("intents/README.md has no index markers. Run `intents.py init` first.")
    index = render_index(load_intents(root), find_queued_numbers(index_text))
    return replace_marked_block(index_text, INDEX_START, INDEX_END, index)


def write_index(root: Path) -> None:
    (root / "intents" / "README.md").write_text(build_index_file(root))


# --- init --------------------------------------------------------------------


def imports_agents_file(claude_file: Path) -> bool:
    return re.search(r"^@(\./)?AGENTS\.md\s*$", claude_file.read_text(), re.MULTILINE) is not None


def find_instruction_files(root: Path) -> list[Path]:
    """AGENTS.md always; CLAUDE.md too when it exists, because Claude Code then ignores AGENTS.md."""
    files = [root / "AGENTS.md"]
    for claude_file in (root / "CLAUDE.md", root / ".claude" / "CLAUDE.md"):
        if claude_file.exists() and not imports_agents_file(claude_file):
            files.append(claude_file)
    return files


def upsert_stanza(instruction_file: Path) -> str:
    """Write the intents stanza into the file and return what happened to it."""
    if not instruction_file.exists():
        instruction_file.write_text("# Agent instructions\n\n" + INSTRUCTIONS_STANZA)
        return "created"
    text = instruction_file.read_text()
    if STANZA_START in text and STANZA_END in text:
        stanza_body = INSTRUCTIONS_STANZA.split("\n", 1)[1].rsplit(STANZA_END, 1)[0]
        updated_text = replace_marked_block(text, STANZA_START, STANZA_END, stanza_body)
        instruction_file.write_text(updated_text)
        return "unchanged" if updated_text == text else "updated"
    instruction_file.write_text(text.rstrip("\n") + "\n\n" + INSTRUCTIONS_STANZA)
    has_older_section = "intents/" in text
    return "added (it already had its own intents text: merge or delete that by hand)" if has_older_section else "added"


def ensure_index_file(root: Path) -> str:
    index_path = root / "intents" / "README.md"
    if not index_path.exists():
        index_path.write_text(INDEX_FILE_TEMPLATE)
        return "created"
    text = index_path.read_text()
    if INDEX_START in text and INDEX_END in text:
        return "kept"
    index_path.write_text(text.rstrip("\n") + f"\n\n{INDEX_START}\n{INDEX_END}\n")
    return "generated index appended (delete the hand-written Open and Archive tables above it)"


def run_init(root: Path, args: argparse.Namespace) -> None:
    archive = root / "intents" / "archive"
    archive.mkdir(parents=True, exist_ok=True)
    if not any(archive.iterdir()):
        (archive / ".gitkeep").touch()
    print(f"intents/README.md: {ensure_index_file(root)}")
    for instruction_file in find_instruction_files(root):
        print(f"{instruction_file.relative_to(root)}: {upsert_stanza(instruction_file)}")
    write_index(root)


# --- changing one intent -----------------------------------------------------


def set_fields(text: str, **fields: str) -> str:
    for key, value in fields.items():
        text, replaced_count = re.subn(rf"^{key}:.*$", f"{key}: {value}", text, count=1, flags=re.MULTILINE)
        if replaced_count == 0:
            raise IntentsError(f"Frontmatter has no `{key}:` line")
    return text


def append_note(text: str, note: str) -> str:
    notes_heading = "" if re.search(r"^## Notes\s*$", text, re.MULTILINE) else "\n## Notes\n"
    return text.rstrip("\n") + f"\n{notes_heading}{note}\n"


def today() -> str:
    return date.today().isoformat()


def slugify(title: str) -> str:
    words = re.findall(r"[a-z0-9]+", title.lower())
    return "-".join(words[:6])


def move_to_archive(root: Path, intent: Intent) -> Path:
    archived_path = root / "intents" / "archive" / intent.path.name
    git = subprocess.run(["git", "mv", str(intent.path), str(archived_path)], cwd=root, capture_output=True)
    if git.returncode != 0:  # untracked file, or not a git repo
        intent.path.rename(archived_path)
    return archived_path


def close_intent(root: Path, intent: Intent, text: str) -> None:
    if intent.status in CLOSED_STATUSES:
        raise IntentsError(f"Intent {intent.number} is already {intent.status}. A closed intent stays closed.")
    intent.path.write_text(text)
    archived_path = move_to_archive(root, intent)
    write_index(root)
    print(archived_path.relative_to(root))


def run_new(root: Path, args: argparse.Namespace) -> None:
    read_index_file(root)
    taken_numbers = [int(intent.number) for intent in load_intents(root)]
    number = f"{max(taken_numbers, default=0) + 1:03d}"
    path = root / "intents" / f"{number}-{slugify(args.title)}.md"
    path.write_text(INTENT_TEMPLATE.format(today=today(), area=args.area, title=args.title))
    write_index(root)
    print(path.relative_to(root))


def run_start(root: Path, args: argparse.Namespace) -> None:
    intent = find_intent(root, args.number)
    if intent.status in CLOSED_STATUSES:
        raise IntentsError(f"Intent {intent.number} is {intent.status}. File a new intent that builds on it.")
    text = set_fields(intent.path.read_text(), status="in-progress", owner=f'"{args.owner}"', updated=today())
    intent.path.write_text(text)
    write_index(root)


def run_block(root: Path, args: argparse.Namespace) -> None:
    intent = find_intent(root, args.number)
    text = set_fields(intent.path.read_text(), status="blocked", updated=today())
    intent.path.write_text(append_note(text, f"- Blocked ({today()}): waiting on {args.on}"))
    write_index(root)


def run_done(root: Path, args: argparse.Namespace) -> None:
    intent = find_intent(root, args.number)
    text = intent.path.read_text()
    unticked_criteria = re.findall(r"^- \[ \] .*$", text, re.MULTILINE)
    if unticked_criteria:
        raise IntentsError(
            f"Intent {intent.number} has {len(unticked_criteria)} unticked acceptance criteria. "
            "Tick them, or split the unfinished ones into a new intent."
        )
    close_intent(root, intent, set_fields(text, status="done", updated=today()))


def run_drop(root: Path, args: argparse.Namespace) -> None:
    intent = find_intent(root, args.number)
    note = f"- Dropped ({today()}): {args.reason}"
    if args.superseded_by:
        note += f" Superseded by intent {args.superseded_by.zfill(3)}."
    text = set_fields(intent.path.read_text(), status="dropped", updated=today())
    close_intent(root, intent, append_note(text, note))


def run_index(root: Path, args: argparse.Namespace) -> None:
    write_index(root)


# --- check -------------------------------------------------------------------


def find_problems(root: Path) -> list[str]:
    intents = load_intents(root)
    index_text = read_index_file(root)
    queued_numbers = find_queued_numbers(index_text)
    open_numbers = {intent.number for intent in intents if intent.status in OPEN_STATUSES}
    problems = []

    seen_numbers: set[str] = set()
    for intent in intents:
        name = intent.path.relative_to(root)
        if intent.number in seen_numbers:
            problems.append(f"{name}: number {intent.number} is used twice")
        seen_numbers.add(intent.number)
        missing_fields = [field for field in REQUIRED_FIELDS if field not in intent.fields]
        if missing_fields:
            problems.append(f"{name}: frontmatter lacks {', '.join(missing_fields)}")
        if intent.status not in OPEN_STATUSES + CLOSED_STATUSES:
            problems.append(f"{name}: unknown status '{intent.status}'")
        if intent.status in CLOSED_STATUSES and not intent.is_archived:
            problems.append(f"{name}: {intent.status} but not in intents/archive/")
        if intent.status in OPEN_STATUSES and intent.is_archived:
            problems.append(f"{name}: {intent.status} but in intents/archive/")

    if len(queued_numbers) > MAX_QUEUED_INTENTS:
        problems.append(f"Up next holds {len(queued_numbers)} intents; the limit is {MAX_QUEUED_INTENTS}")
    for number in queued_numbers:
        if number not in open_numbers:
            problems.append(f"Up next lists intent {number}, which is not open")
    if build_index_file(root) != index_text:
        problems.append("intents/README.md index is stale: run `intents.py index`")
    return problems


def run_check(root: Path, args: argparse.Namespace) -> None:
    problems = find_problems(root)
    if problems:
        raise IntentsError("\n".join(problems))
    print("intents: ok")


# --- command line ------------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, help="repo root (default: the git toplevel, else the current folder)")
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("init", help="scaffold intents/ and write the stanza into AGENTS.md (and CLAUDE.md if present)").set_defaults(run=run_init)

    new = commands.add_parser("new", help="create the next intent")
    new.add_argument("title")
    new.add_argument("--area", required=True)
    new.set_defaults(run=run_new)

    start = commands.add_parser("start", help="set an intent in-progress")
    start.add_argument("number")
    start.add_argument("--owner", required=True)
    start.set_defaults(run=run_start)

    block = commands.add_parser("block", help="set an intent blocked")
    block.add_argument("number")
    block.add_argument("--on", required=True, help="what it waits on")
    block.set_defaults(run=run_block)

    done = commands.add_parser("done", help="finish and archive an intent")
    done.add_argument("number")
    done.set_defaults(run=run_done)

    drop = commands.add_parser("drop", help="drop and archive an intent")
    drop.add_argument("number")
    drop.add_argument("--reason", required=True)
    drop.add_argument("--superseded-by", metavar="NUMBER")
    drop.set_defaults(run=run_drop)

    commands.add_parser("index", help="regenerate the Open and Archive tables").set_defaults(run=run_index)
    commands.add_parser("check", help="exit 1 if the index is stale or an intent breaks the rules").set_defaults(run=run_check)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    root = (args.root or find_repo_root()).resolve()
    try:
        args.run(root, args)
    except IntentsError as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
