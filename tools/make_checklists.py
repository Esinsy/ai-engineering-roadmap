"""Build one complete checklist per study source from the real source files.

Run from the repo root:  .venv/bin/python tools/make_checklists.py
Writes notes/checklists/<source>.md. Existing ticks ([x], [-], [~]) are kept,
so the script can be re-run after a repo is updated.

Rule of the plan: no chapter, lesson, notebook or bonus folder of a study
source is skipped. Items appear in the order the source teaches them.
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notes" / "checklists"


def B(topic: str, name: str) -> Path:
    return ROOT / topic / "_books" / name


def nice(p: str) -> str:
    s = Path(p).stem
    s = re.sub(r"[_-]+", " ", s).strip()
    return s[:1].upper() + s[1:]


def rel(p: Path) -> str:
    return os.path.relpath(p, ROOT)


def title_of(f: Path) -> str:
    """First markdown heading of a notebook, else a cleaned file name."""
    if f.suffix == ".ipynb":
        try:
            nb = json.loads(f.read_text(errors="ignore"))
            for cell in nb.get("cells", []):
                if cell.get("cell_type") == "markdown":
                    for line in "".join(cell.get("source", [])).splitlines():
                        m = re.match(r"#{1,3}\s+(.+)", line.strip())
                        if m:
                            t = re.sub(r"<[^>]+>|\*\*|`", "", m.group(1)).strip()
                            if t:
                                return f"{nice(f.name)} — {t[:90]}"
        except Exception:
            pass
    return nice(f.name)


# ---------- source definitions -------------------------------------------------
def static(items):
    return [(None, i, None) for i in items]


def practical_python():
    base = ROOT / "01-python/01-practical-python/_reference-repo/Notes"
    out = []
    for d in sorted(base.glob("[0-9]*")):
        for f in sorted(d.glob("[0-9]*.md")):
            out.append((nice(d.name), f"{f.stem.replace('_', ' ')}", rel(f)))
    return out


def notebooks(folder: Path, pattern="*.ipynb", group_by_parent=False, exclude=()):
    out = []
    for f in sorted(folder.rglob(pattern)):
        rp = rel(f)
        if any(x in rp for x in exclude) or "/." in rp or ".ipynb_checkpoints" in rp:
            continue
        grp = nice(f.parent.name) if group_by_parent else None
        out.append((grp, title_of(f), rp))
    return out


def courses():
    base = B("13-llm-applications", "courses")
    order = ["anthropic_api_fundamentals", "prompt_engineering_interactive_tutorial",
             "real_world_prompting", "prompt_evaluations", "tool_use"]
    out = []
    for c in order:
        for f in sorted((base / c).rglob("*.ipynb")):
            if ".ipynb_checkpoints" in str(f):
                continue
            out.append((nice(c), nice(f.parent.name if f.parent.name != c else f.name), rel(f)))
    return out


def cookbooks():
    base = B("13-llm-applications", "claude-cookbooks")
    reg = base / "registry.yaml"
    items = []
    if reg.exists():
        title, path = None, None
        for line in reg.read_text().splitlines():
            m = re.match(r"- title: (.*)", line)
            if m:
                title = m.group(1).strip().strip("'\"")
            m = re.match(r"\s+path: (.*)", line)
            if m and title:
                path = m.group(1).strip()
                items.append((path.split("/")[0], title, rel(base / path)))
                title = None
    listed = {i[2] for i in items}
    for f in sorted(base.rglob("*.ipynb")):
        rp = rel(f)
        if rp in listed or "/tests/" in rp or "/scripts/" in rp or ".ipynb_checkpoints" in rp:
            continue
        items.append((rp.split("/")[3], nice(f.name), rp))
    items.sort(key=lambda x: (x[0], x[2]))
    return items


def rag_techniques():
    base = B("13-llm-applications", "RAG_Techniques")
    readme = (base / "README.md").read_text(errors="ignore")
    seen, out = set(), []
    for m in re.finditer(r"all_rag_techniques/([\w\-\.]+\.ipynb)", readme):
        n = m.group(1)
        if n not in seen and (base / "all_rag_techniques" / n).exists():
            seen.add(n)
            out.append((None, nice(n), rel(base / "all_rag_techniques" / n)))
    for f in sorted((base / "all_rag_techniques").glob("*.ipynb")):
        if f.name not in seen:
            out.append((None, nice(f.name), rel(f)))
    for f in sorted((base / "evaluation").rglob("*.ipynb")):
        out.append(("Evaluation", nice(f.name), rel(f)))
    return out


def raschka():
    base = B("12-llm-foundations", "LLMs-from-scratch")
    order = ["appendix-A", "ch01", "ch02", "ch03", "ch04", "ch05", "appendix-D",
             "ch06", "appendix-E", "ch07", "appendix-B", "appendix-C"]
    out = []
    for c in order:
        d = base / c
        if not d.exists():
            continue
        subs = sorted([s for s in d.iterdir() if s.is_dir() and not s.name.startswith(".")])
        if not subs:
            out.append((c, "README / chapter notes", rel(d / "README.md")))
        for s in subs:
            out.append((c, nice(s.name), rel(s)))
    return out


def molnar():
    base = B("04-machine-learning", "interpretable-ml-book") / "manuscript"
    y = (base / "_quarto.yml").read_text()
    seg = y.split("chapters:", 1)[1].split("bibliography", 1)[0]
    out, part = [], None
    for line in seg.splitlines():
        m = re.search(r'part:\s*"(.*)"', line)
        if m:
            part = m.group(1)
            continue
        m = re.search(r"-\s+([\w\-]+\.qmd)", line)
        if m and m.group(1) not in ("index.qmd", "cite.qmd", "acknowledgements.qmd",
                                     "references.qmd", "r-packages.qmd", "translations.qmd"):
            out.append((part or "Introduction", nice(m.group(1)), rel(base / m.group(1))))
    return out


def subdirs(folder: Path, depth1=True):
    out = []
    for d in sorted(p for p in folder.iterdir() if p.is_dir() and not p.name.startswith(".")):
        subs = sorted(p for p in d.iterdir() if p.is_dir() and not p.name.startswith(".")) if depth1 else []
        if subs:
            for s in subs:
                out.append((nice(d.name), nice(s.name), rel(s)))
        else:
            out.append((None, nice(d.name), rel(d)))
    return out


def files(folder: Path, exts=(".md", ".mdx", ".qmd", ".ipynb"), exclude=()):
    out = []
    for f in sorted(folder.rglob("*")):
        rp = rel(f)
        if f.suffix in exts and not any(x in rp for x in exclude) and "/." not in rp:
            out.append((nice(f.parent.name), nice(f.name), rp))
    return out


def outline(key):
    data = json.loads((ROOT / "tools/books.json").read_text())[key]
    lvl = data.get("chapter_level", 0)
    return [(None, f"{o['title']} (pp. {o['start']}–{o['end']})", data["path"])
            for o in data["outline"] if o["level"] == lvl]


SOURCES = {
    "practical-python": ("Practical Python (Beazley) — all lessons", practical_python),
    "mckinney": ("Python for Data Analysis, 3e (McKinney) — all chapters and appendices", lambda: [
        (None, t, (f"01-python/_books/pydata-book/{f}" if f else None)) for t, f in [
            ("Ch01 Preliminaries", None),
            ("Ch02 Python Language Basics, IPython, and Jupyter Notebooks", "ch02.ipynb"),
            ("Ch03 Built-In Data Structures, Functions, and Files", "ch03.ipynb"),
            ("Ch04 NumPy Basics: Arrays and Vectorized Computation", "ch04.ipynb"),
            ("Ch05 Getting Started with pandas", "ch05.ipynb"),
            ("Ch06 Data Loading, Storage, and File Formats", "ch06.ipynb"),
            ("Ch07 Data Cleaning and Preparation", "ch07.ipynb"),
            ("Ch08 Data Wrangling: Join, Combine, and Reshape", "ch08.ipynb"),
            ("Ch09 Plotting and Visualization", "ch09.ipynb"),
            ("Ch10 Data Aggregation and Group Operations", "ch10.ipynb"),
            ("Ch11 Time Series", "ch11.ipynb"),
            ("Ch12 Introduction to Modeling Libraries in Python", "ch12.ipynb"),
            ("Ch13 Data Analysis Examples", "ch13.ipynb"),
            ("Appendix A Advanced NumPy", "appa.ipynb"),
            ("Appendix B More on the IPython System", "appb.ipynb")]]),
    "numpy-100": ("numpy-100 — all 100 exercises",
                  lambda: static([f"Exercises {i}–{i + 24}" for i in (1, 26, 51, 76)])),
    "pandas-exercises": ("pandas_exercises — every exercise notebook",
                         lambda: notebooks(B("01-python", "pandas_exercises"), "Exercises.ipynb", True)),
    "storytelling-with-data": ("Storytelling with Data (Knaflic) — all chapters", lambda: static([
        "Introduction", "1 The importance of context", "2 Choosing an effective visual",
        "3 Clutter is your enemy!", "4 Focus your audience's attention", "5 Think like a designer",
        "6 Dissecting model visuals", "7 Lessons in storytelling", "8 Pulling it all together",
        "9 Case studies", "10 Final thoughts"])),
    "think-stats": ("Think Stats 3e — all chapters",
                    lambda: notebooks(B("03-statistics-and-causal", "think-stats-3e") / "nb", "chap*.ipynb")),
    "geron": ("Hands-On ML with Scikit-Learn and PyTorch (Géron) — all chapters, appendices, math/tools notebooks",
              lambda: notebooks(B("04-machine-learning", "handson-mlp"), "*.ipynb", exclude=("index.ipynb",))),
    "molnar": ("Interpretable Machine Learning (Molnar) — all chapters", molnar),
    "raschka": ("Build a LLM from Scratch (Raschka) — all chapters, appendices and bonus folders", raschka),
    "huyen": ("AI Engineering (Huyen) — all chapters + aie-book notes", lambda: static([
        "1 Introduction to Building AI Applications with Foundation Models",
        "2 Understanding Foundation Models", "3 Evaluation Methodology", "4 Evaluate AI Systems",
        "5 Prompt Engineering", "6 RAG and Agents", "7 Finetuning", "8 Dataset Engineering",
        "9 Inference Optimization", "10 AI Engineering Architecture and User Feedback"]) +
        files(B("14-llmops", "aie-book"), (".md",), ("README", "translations", "misalignment"))),
    "ddia": ("Designing Data-Intensive Applications, 2e — all chapters", lambda: static([
        "1 Trade-Offs in Data Systems Architecture", "2 Defining Nonfunctional Requirements",
        "3 Data Models and Query Languages", "4 Storage and Retrieval", "5 Encoding and Evolution",
        "6 Replication", "7 Sharding", "8 Transactions", "9 The Trouble with Distributed Systems",
        "10 Consistency and Consensus", "11 Batch Processing", "12 Stream Processing",
        "13 A Philosophy of Streaming Systems", "14 Doing the Right Thing", "Glossary"])),
    "konieczny": ("Data Engineering Design Patterns (Konieczny) — all chapters + every pattern's code",
                  lambda: static([
                      "1 Introducing Data Engineering Design Patterns", "2 Data Ingestion", "3 Error Management",
                      "4 Idempotency", "5 Data Value", "6 Data Flow", "7 Data Security", "8 Data Storage",
                      "9 Data Quality", "10 Data Observability"]) +
                  subdirs(B("08-data-engineering", "data-engineering-design-patterns-book"))),
    "tlcl": ("The Linux Command Line (Shotts) — all chapters", lambda: outline("tlcl")),
    "progit": ("Pro Git — all chapters", lambda: outline("progit")),
    "anthropic-courses": ("anthropics/courses — all 5 courses, every lesson", courses),
    "claude-cookbooks": ("anthropics/claude-cookbooks — every notebook", cookbooks),
    "rag-techniques": ("NirDiamant/RAG_Techniques — every technique + evaluation", rag_techniques),
    "langchain-academy": ("langchain-academy — every module notebook",
                          lambda: notebooks(B("13-llm-applications", "langchain-academy"), "*.ipynb", True,
                                            ("studio",))),
    "evals-skills": ("hamelsmu/evals-skills — every skill",
                     lambda: [(None, "Meta-skill and questions", "14-llmops/_books/evals-skills/meta-skill.md")] +
                     subdirs(B("14-llmops", "evals-skills") / "skills", False)),
    "bedrock-workshop": ("aws-samples/amazon-bedrock-workshop — every lab",
                         lambda: notebooks(B("10-aws", "amazon-bedrock-workshop"), "*.ipynb", True)),
    "docker-curriculum": ("docker-curriculum — every section, in the site's order", lambda: [
        x for d in ("introduction", "getting-started", "hello-world", "webapps-with-docker",
                    "multi-container-environments", "modern-docker", "conclusion")
        for x in files(B("07-docker-and-kubernetes", "docker-curriculum") / "starlight/src/content/docs" / d,
                       (".md", ".mdx"))]),
    "pyspark": ("Introduction to PySpark + Learning Spark v2 code — every chapter",
                lambda: files(B("08-data-engineering", "introduction-to-pyspark") / "Chapters", (".qmd",)) +
                subdirs(B("08-data-engineering", "learning-spark-v2-code"), False)),
    "aiml-interviews": ("alirezadir/AIMLInterviews — every chapter",
                        lambda: files(B("interview-practice", "AIMLInterviews") / "src", (".md",)) +
                        files(B("interview-practice", "AIMLInterviews") / "v3", (".md",))),
    "de-interview-questions": ("OBenner/data-engineering-interview-questions — every section",
                               lambda: [(None, m.group(2), "interview-practice/_books/data-engineering-interview-questions/content/" + m.group(1))
                                        for m in re.finditer(r'href="\./content/([\w\-]+\.md)">([^<]+)</a>',
                                                             (B("interview-practice", "data-engineering-interview-questions") / "README.md").read_text(errors="ignore"))
                                        if m.group(1) != "full.md"]),
}


def keep_ticks(path: Path):
    done = {}
    if path.exists():
        for line in path.read_text().splitlines():
            m = re.match(r"- \[(.)\] (.+?)(?:  ·  `.*`)?$", line)
            if m:
                done[m.group(2)] = m.group(1)
    return done


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    summary = []
    for key, (title, fn) in SOURCES.items():
        path = OUT / f"{key}.md"
        try:
            items = fn()
        except Exception as e:  # source missing: say so, never silently skip
            items = []
            note = f"> Source not found on this machine ({type(e).__name__}). Clone it into `_books/` and re-run.\n"
        else:
            note = ""
        ticks = keep_ticks(path)
        lines = [f"# {title}", "", "Generated by `tools/make_checklists.py` from the real source. "
                 "Ticks: `[x]` done · `[~]` in progress · `[-]` skipped on request.", "", note]
        grp = object()
        for g, name, p in items:
            if g != grp:
                if g:
                    lines += ["", f"## {g}", ""]
                grp = g
            label = name
            mark = ticks.get(label, " ")
            lines.append(f"- [{mark}] {label}" + (f"  ·  `{p}`" if p else ""))
        path.write_text("\n".join(lines).rstrip() + "\n")
        summary.append((key, len(items)))
    for k, n in summary:
        print(f"{k:28s} {n:4d} items")


if __name__ == "__main__":
    main()
