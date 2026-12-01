"""Wiki lint. Run: .venv/Scripts/python.exe wiki/lint.py

Errors (exit code 1):
  - broken [[wiki-links]] (not a wiki page and not a memory slug)
  - duplicate page names (names must be unique across the wiki)
  - orphan pages (no inbound link from any other page)
  - page-format violations (H1 first line, **Summary**, **Last updated**)
  - strategy pages missing from the pipeline or missing their **Status** line
  - experiment pages missing their **Verdict** line
  - `raw/...` or `templates/...` citations that do not resolve

Warnings (reported, exit code 0):
  - status.md not updated in STALE_DAYS or more
  - files at the top of raw/ waiting to be filed
  - bot journal days (data/journal/*.jsonl) with no review page in wiki/journal/
"""
import collections
import datetime
import io
import os
import re
import sys

WIKI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(WIKI)
RAW = os.path.join(REPO, "raw")
BOT_JOURNAL = os.path.join(REPO, "data", "journal")

# Claude Code keeps per-project memory under a slug of the repo path. A
# [[link]] that matches a memory slug is intentional, not broken.
MEMORY_DIR = os.path.join(
    os.path.expanduser("~"), ".claude", "projects",
    re.sub(r"[^A-Za-z0-9]", "-", REPO), "memory")

STALE_DAYS = 7

# folder -> the line every page in it must carry near the top
REQUIRED_LINE = {"strategies": "**Status**", "experiments": "**Verdict**"}

LINK_RE = re.compile(r"\[\[([a-z0-9\-]+)\]\]")
# a [[link]] written inside `code` or a ``` block is an example, not a link
CODE_RE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
CITE_RE = re.compile(r"`((?:raw|templates)/[^`\s]+)`")
DATE_RE = re.compile(r"\*\*Last updated\*\*:\s*(\d{4}-\d{2}-\d{2})")


def read(path):
    with io.open(path, encoding="utf-8") as f:
        return f.read()


def links(txt):
    return set(LINK_RE.findall(CODE_RE.sub("", txt)))


def folder(path):
    parts = os.path.relpath(path, WIKI).replace(os.sep, "/").split("/")
    return parts[0] if len(parts) >= 2 else None


def section(title, items, empty="none"):
    print("")
    print("--- %s ---" % title)
    for line in items:
        print("  " + line)
    if not items:
        print("  " + empty)


def main():
    pages, dupes = {}, []
    for root, _dirs, files in os.walk(WIKI):
        for f in sorted(files):
            if not f.endswith(".md"):
                continue
            name, path = f[:-3], os.path.join(root, f)
            if name in pages:
                dupes.append("%s: %s and %s" % (
                    name, os.path.relpath(pages[name], REPO),
                    os.path.relpath(path, REPO)))
            pages[name] = path
    texts = {n: read(p) for n, p in pages.items()}

    memory = set()
    if os.path.isdir(MEMORY_DIR):
        memory = {f[:-3] for f in os.listdir(MEMORY_DIR)
                  if f.endswith(".md") and f != "MEMORY.md"}

    inbound = collections.Counter()
    broken = []
    for name, txt in sorted(texts.items()):
        for t in sorted(links(txt)):
            if t in pages:
                if t != name:
                    inbound[t] += 1
            elif t not in memory:
                broken.append("[[%s]]  <- %s" % (t, name))

    orphans = sorted(n for n in pages if n != "index" and inbound[n] == 0)

    fmt = []
    for name, txt in sorted(texts.items()):
        head = txt[:1500]
        miss = [k for k in ("**Summary**", "**Last updated**") if k not in head]
        if not txt.startswith("# "):
            miss.insert(0, "H1 first line")
        if miss:
            fmt.append("%-28s %s" % (name, ", ".join(miss)))

    funnel = []
    listed = links(texts.get("pipeline", ""))
    for name, path in sorted(pages.items()):
        kind = folder(path)
        if kind not in REQUIRED_LINE:
            continue
        if kind == "strategies" and name not in listed:
            funnel.append("%-28s strategy not listed in pipeline" % name)
        if REQUIRED_LINE[kind] not in texts[name][:1500]:
            funnel.append("%-28s missing its %s line" % (name, REQUIRED_LINE[kind]))

    dead = []
    for name, txt in sorted(texts.items()):
        for c in sorted(set(CITE_RE.findall(txt))):
            if any(p in c for p in ("<", "YYYY", "*")):
                continue  # a pattern or placeholder, not a real path
            if not os.path.exists(os.path.join(REPO, c)):
                dead.append("%-40s <- %s" % (c, name))

    warn = []
    m = DATE_RE.search(texts.get("status", ""))
    if m:
        updated = datetime.date.fromisoformat(m.group(1))
        age = (datetime.date.today() - updated).days
        if age >= STALE_DAYS:
            warn.append("status.md last updated %d days ago (%s)" % (age, updated))
    else:
        warn.append("status.md has no parseable **Last updated** date")

    if os.path.isdir(RAW):
        waiting = sorted(f for f in os.listdir(RAW)
                         if f not in ("README.md", "filed", ".gitkeep"))
        if waiting:
            warn.append("%d item(s) in raw/ waiting to be filed: %s" % (
                len(waiting), ", ".join(waiting[:5])))

    if os.path.isdir(BOT_JOURNAL):
        days = sorted(f[:-6] for f in os.listdir(BOT_JOURNAL) if f.endswith(".jsonl"))
        unreviewed = [d for d in days if d not in pages]
        if unreviewed:
            warn.append("%d paper day(s) with no wiki/journal page: %s" % (
                len(unreviewed), ", ".join(unreviewed[-5:])))

    print("PAGES: %d   MEMORY SLUGS: %d" % (len(pages), len(memory)))
    section("BROKEN LINKS", broken)
    section("DUPLICATE PAGE NAMES", dupes)
    section("ORPHANS (no inbound wiki link)", orphans)
    section("FORMAT", fmt, "all pages conform")
    section("STRATEGIES AND EXPERIMENTS", funnel,
            "every strategy is on the pipeline; every page has its status line")
    section("DEAD raw/ AND templates/ CITATIONS", dead, "all cited files resolve")
    section("WARNINGS", warn)

    errors = len(broken) + len(dupes) + len(orphans) + len(fmt) + len(funnel) + len(dead)
    print("")
    print("RESULT: %s" % ("clean" if not errors else "%d problem(s)" % errors))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
