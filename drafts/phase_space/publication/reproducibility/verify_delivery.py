"""Read-only acceptance checks for the given research package."""
import argparse
from pathlib import Path
import csv
from collections import Counter
from hashlib import sha256
import json
import re
import fitz

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--use-build-pdfs", action="store_true", help="Read main.pdf and supplement.pdf from reproducibility/build/ (useful when root PDFs are viewer-locked on Windows).")
cli_args = parser.parse_args()

pub = Path(__file__).resolve().parents[1]
pdf_dir = (pub / "reproducibility" / "build") if cli_args.use_build_pdfs else pub
needed = """FINAL_REVISION_REPORT.md AUTHOR_CONFIRMATION.md supplement_parts/final_results.tex main.tex main.pdf supplement.tex supplement.pdf references.bib STATUS.md source_manifest.json source_versions.md theorem_registry.json theorem_registry.md dependency_graph.md unresolved_problems.md mathematical_audit.md proof_dependencies.md blocking_issues.md literature_review.md novelty_matrix.md cover_letter.md prl_justification.md limitations.md AI_use_record.md supervisor_brief.md human_learning_guide.md anticipated_questions.md reproducibility/README.md peer_review/responses.md reproducibility/layout_and_length.md""".split()
for name in needed:
    assert (pub / name).is_file() and (pub / name).stat().st_size > 0, name
source = json.loads((pub / "source_manifest.json").read_text(encoding="utf8"))["files"]
for row in source:
    assert sha256((pub / row["frozen"]).read_bytes()).hexdigest() == row["sha256"]
for path in (pub / "reproducibility" / "pdf_version_comparison.json",):
    j = json.loads(path.read_text(encoding="utf8"))
    assert len(j) == 9 and all(not r["changed_text_pages"] and r["compilation_exit"] == [0, 0] for r in j)
    assert sum(r["original_pages"] for r in j) == 68
registry = json.loads((pub / "theorem_registry.json").read_text(encoding="utf8"))
counts = Counter(r["status"] for r in registry)
assert len({r["id"] for r in registry}) == len(registry) == 113
for status, count in counts.items():
    assert f"{count} {status}" in (pub / "STATUS.md").read_text(encoding="utf8"), f"Missing {count} {status} in STATUS.md"
for tag in "ABC":
    for i in (1, 2, 3, 4):
        assert (pub / f"peer_review/{tag}_round{i}.md").is_file(), f"Missing {tag}_round{i}.md"
main_tex = (pub / "main.tex").read_text(encoding="utf8")
abs_match = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", main_tex, re.S)
assert abs_match, "Missing abstract in main.tex"
abs_len = len(re.sub(r"\s+", " ", abs_match.group(1).strip()))
assert abs_len <= 600, f"PRL abstract exceeds 600 chars: {abs_len}"
layout = json.loads((pub/"verification_logs/final_revision/layout.json").read_text(encoding="utf8"))
assert layout["estimated_total"] <= layout["prl_limit"]
assert set(layout["reference_checks"]["supplement"]["citations"]) <= set(layout["reference_checks"]["main"]["compiled_bibitems"])
for pdf, details in layout["pdfs"].items():
    pages = details["pages"]
    target = pdf_dir / (pdf + ".pdf")
    with fitz.open(target) as f:
        assert len(f) == pages, f"{pdf}.pdf expected {pages} pages, got {len(f)}"
        assert all(page.get_text().strip() for page in f)
        assert "??" not in "\n".join(page.get_text() for page in f)
    assert sha256(target.read_bytes()).hexdigest() == details["sha256"]
    assert sha256(target.read_bytes()).hexdigest() in (pub / "reproducibility/layout_and_length.md").read_text(encoding="utf8")
for i in (1, 2, 3):
    with fitz.open(pub / f"figures/fig{i}.pdf") as f:
        assert len(f) == 1 and not f[0].get_images()
with (pub / "reproducibility/figures/data/fig2_finite_cats.csv").open(encoding="utf8") as f:
    assert len(list(csv.DictReader(f))) == 244
with (pub/"reproducibility/figures/data/fig2_experimental_scale.csv").open(encoding="utf8") as f:
    rows = list(csv.DictReader(f))
    assert len(rows) == len({(r["a"],r["eta"]) for r in rows}) == 22
    for r in rows:
        assert 0 < float(r["defect_lo"]) <= float(r["defect"]) <= float(r["defect_hi"])
        assert float(r["ratio_lo"]) <= float(r["scaled_ratio"]) <= float(r["ratio_hi"])
        assert abs(float(r["independent_order48"]) - float(r["scaled_ratio"])) < 1e-9
        if float(r["eta"]) == 0.5:
            assert float(r["negativity"]) == 0
with (pub / "reproducibility/figures/data/fig3_finite_monomials.csv").open(encoding="utf8") as f:
    mrows = list(csv.DictReader(f))
    assert len(mrows) == len({(r["U"], r["k"]) for r in mrows}) == 34
    for r in mrows:
        assert float(r["centering_bound"]) < 1.0
        assert float(r["ratio_lo"]) <= float(r["ratio"]) <= float(r["ratio_hi"])
        assert float(r["ratio_enclosure_radius"]) < 0.0014
assert "Passed 35/35 scalar checks." in (pub / "reproducibility/figures/wolfram_verification.log").read_text(encoding="utf8", errors="replace")
for name in ["identities","edge_cases"]:
    assert "ALL_TRUE = True" in (pub/f"verification_logs/final_revision/{name}.log").read_text(encoding="utf-8-sig")
reports = []
for path in (pub / "verification_logs/source_runs").glob("*.json"):
    if path.name in {"environment.json", "summary.json"}:
        continue
    data = json.loads(path.read_text(encoding="utf8"))
    if isinstance(data, dict) and "status" in data:
        reports.append(data)
assert len(reports) == 22 and all(x["status"] == "OK" for x in reports)
unresolved = []
external_to_package = set()
for doc in pub.rglob("*.md"):
    if (pub/"peer_review/pre_final_revision") in doc.parents:
        continue  # Frozen excerpts resolve their links only in the historical full package.
    for url in re.findall(r"\]\(([^)\s]+)\)", doc.read_text(encoding="utf8")):
        if url.startswith(("http:", "https:", "#", "mailto:")):
            continue
        url = url.split("#")[0].strip("<>")
        url = re.sub(r":\d+(?:[–-]\d+)?$", "", url)
        if re.match("^/[A-Za-z]:/", url):
            url = url[1:]
        if not (re.search(r"\.(?:json|md|py|wl|txt|log|tex|pdf|csv|bib|npz|blg|ps1)$", url, re.I) or re.fullmatch(r"[a-zA-Z_./-]+", url)):
            continue
        target = (doc.parent / url).resolve()
        if not target.exists():
            unresolved.append((str(doc.relative_to(pub)), url))
        elif not target.is_relative_to(pub):
            external_to_package.add(str(target))
print(f"Deliverables OK; abstract {abs_len}<=600 chars, {len(source)} frozen files, 9 historical PDFs (68 pages), 113 unique records, 22 source runs, 244 main-panel + 22 finite-cat + 34 monomial rows, 35/35 Wolfram figure checks, 12 simulated review reports (Rounds 1-4).")
print("Status", dict(counts), "; verified delivered PDFs by page count and SHA-256.")
print("Missing local Markdown paths:", unresolved[:35], "; total", len(unresolved))
print("Referenced original files outside the package:", len(external_to_package))
if unresolved:
    raise SystemExit(1)
