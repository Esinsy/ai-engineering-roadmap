#!/usr/bin/env python3
"""Read the real text of a book chapter so lessons are taught from the source, not from memory.

Usage (from the repo root, with the project venv):
    .venv/bin/python tools/read_chapter.py list
    .venv/bin/python tools/read_chapter.py toc islp
    .venv/bin/python tools/read_chapter.py read islp "4 Classification"
    .venv/bin/python tools/read_chapter.py read islp "Logistic Regression" --max-chars 15000
    .venv/bin/python tools/read_chapter.py read islp --pages 144-150
    .venv/bin/python tools/read_chapter.py read facure 04          (notebook books: number or name part)
    .venv/bin/python tools/read_chapter.py find tlcl "redirection"  (which chapter/pages mention a word)

Books are listed in tools/books.json. PDFs live in each topic's _books/ folder (git-ignored).
Output starts with a header line: book, chapter, pages — quote it in the lesson's 📍 line.
"""
import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG = os.path.join(ROOT, "tools", "books.json")


def load():
    with open(CATALOG, encoding="utf-8") as f:
        return json.load(f)


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def pdf_text(path, start, end):
    try:
        import pypdf  # noqa: WPS433
        r = pypdf.PdfReader(path)
        parts = []
        for p in range(start - 1, min(end, len(r.pages))):
            parts.append(f"\n--- page {p + 1} ---\n" + (r.pages[p].extract_text() or ""))
        return "".join(parts)
    except ImportError:
        if shutil.which("pdftotext"):
            out = subprocess.run(["pdftotext", "-layout", "-f", str(start), "-l", str(end), path, "-"],
                                 capture_output=True, text=True, check=False)
            return out.stdout
        sys.exit("pypdf is not installed. Run: .venv/bin/pip install pypdf")


def nb_text(path):
    with open(path, encoding="utf-8") as f:
        nb = json.load(f)
    out = []
    for c in nb.get("cells", []):
        src = "".join(c.get("source", []))
        if c.get("cell_type") == "markdown":
            out.append(src)
        elif c.get("cell_type") == "code":
            out.append("```python\n" + src + "\n```")
    return "\n\n".join(out)


def match_entry(outline, query):
    q = norm(query)
    exact = [e for e in outline if norm(e["title"]) == q]
    if exact:
        return exact[0]
    starts = [e for e in outline if norm(e["title"]).startswith(q)]
    if starts:
        return starts[0]
    contains = [e for e in outline if q in norm(e["title"])]
    if contains:
        return sorted(contains, key=lambda e: e["level"])[0]
    return None


def files_for(book):
    return sorted(glob.glob(os.path.join(ROOT, book["glob"]), recursive=True))


def cmd_list(cat, _):
    for k, b in cat.items():
        if b["type"] == "pdf":
            ok = os.path.exists(os.path.join(ROOT, b["path"]))
        else:
            ok = bool(files_for(b))
        print(f"{k:12} {'OK ' if ok else 'MISSING'}  {b['title']}")


def cmd_toc(cat, a):
    b = cat[a.book]
    if b["type"] == "pdf":
        for e in b["outline"]:
            print(f"{'  ' * e['level']}{e['title']}  (p. {e['start']}-{e['end']})")
    else:
        for f in files_for(b):
            print(os.path.relpath(f, ROOT))


def cmd_read(cat, a):
    b = cat[a.book]
    if b["type"] == "pdf":
        path = os.path.join(ROOT, b["path"])
        if a.pages:
            s, _, e = a.pages.partition("-")
            start, end, title = int(s), int(e or s), f"pages {a.pages}"
        else:
            e = match_entry(b["outline"], a.chapter or "")
            if not e:
                sys.exit(f"No chapter matches '{a.chapter}'. Try: read_chapter.py toc {a.book}")
            start, end, title = e["start"], e["end"], e["title"]
        text = pdf_text(path, start, end)
        header = f"[{b['title']}] {title} — pages {start}-{end} — {b['path']}"
    else:
        q = norm(a.chapter or "")
        hits = [f for f in files_for(b) if q and q in norm(os.path.relpath(f, os.path.join(ROOT, os.path.dirname(b["glob"].split("*")[0]))))]
        if not hits:
            sys.exit(f"No file matches '{a.chapter}'. Try: read_chapter.py toc {a.book}")
        f = hits[0]
        text = nb_text(f) if f.endswith(".ipynb") else open(f, encoding="utf-8").read()
        header = f"[{b['title']}] {os.path.relpath(f, ROOT)}"
    print(header)
    if len(text) > a.max_chars:
        print(text[: a.max_chars])
        print(f"\n[truncated at {a.max_chars} chars of {len(text)}; read the rest with --pages or a section title]")
    else:
        print(text)


def cmd_find(cat, a):
    b = cat[a.book]
    word = a.chapter.lower()
    if b["type"] != "pdf":
        for f in files_for(b):
            t = nb_text(f) if f.endswith(".ipynb") else open(f, encoding="utf-8").read()
            n = t.lower().count(word)
            if n:
                print(f"{n:4}  {os.path.relpath(f, ROOT)}")
        return
    path = os.path.join(ROOT, b["path"])
    text = pdf_text(path, 1, b["pages"])
    pages = re.split(r"\n--- page (\d+) ---\n", text)
    found = []
    for i in range(1, len(pages) - 1, 2):
        if word in pages[i + 1].lower():
            found.append(int(pages[i]))
    for p in found[:40]:
        chap = [e["title"] for e in b["outline"] if e["start"] <= p <= e["end"] and e["level"] <= b.get("chapter_level", 0) + 1]
        print(f"p. {p:4}  {' > '.join(chap[-2:])}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["list", "toc", "read", "find"])
    ap.add_argument("book", nargs="?")
    ap.add_argument("chapter", nargs="?")
    ap.add_argument("--pages")
    ap.add_argument("--max-chars", type=int, default=40000)
    a = ap.parse_args()
    cat = load()
    if a.cmd != "list" and a.book not in cat:
        sys.exit(f"Unknown book '{a.book}'. Known: {', '.join(cat)}")
    {"list": cmd_list, "toc": cmd_toc, "read": cmd_read, "find": cmd_find}[a.cmd](cat, a)


if __name__ == "__main__":
    main()
