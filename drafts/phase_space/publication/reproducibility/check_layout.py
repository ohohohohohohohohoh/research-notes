"""Estimate PRL length and inspect the compiled manuscript and supplement.

Requires PyMuPDF, LaTeX with the CTAN wordcount package, and Poppler's
pdftoppm only when rendering. TeXcount and Ghostscript are optional.
"""

from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

import fitz


DISPLAY = r"equation\*?|align\*?|alignat\*?|flalign\*?|gather\*?|multline\*?|displaymath|eqnarray\*?"
DISPLAY_RE = re.compile(rf"\\begin\{{(?P<env>{DISPLAY})\}}(?P<rows>.*?)\\end\{{(?P=env)\}}|\\\[(?P<bracket>.*?)\\\]", re.S)
FIGURE_RE = re.compile(r"\\begin\{(?P<env>figure\*?)\}(?:\[[^]]*\])?(?P<content>.*?)\\end\{(?P=env)\}", re.S)
IMAGE_RE = re.compile(r"\\includegraphics(?:\[(?P<options>[^]]*)\])?\{(?P<asset>[^}]+)\}")
COUNT_LIMIT = 3750


def run(argv, *, cwd=None, input_text=None):
    return subprocess.run(argv, cwd=cwd, input=input_text, capture_output=True,
                          text=True, encoding="utf-8", errors="replace", timeout=120, check=False)


def read(path):
    return path.read_text(encoding="utf-8")


def without_comments(source):
    return re.sub(r"(?<!\\)%[^\n]*(?:\n|$)", "", source)


def source_tree(path):
    def include(match):
        name = Path(match[1])
        return source_tree(path.parent / (name if name.suffix else name.with_suffix(".tex")))

    return re.sub(r"\\input\{([^}]+)\}", include, without_comments(read(path)))


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


def strip_counted_body(source):
    preamble, core = source.split(r"\begin{document}", 1)
    core = core.split(r"\maketitle", 1)[1]
    core = re.split(r"\\bibliography\{|\\begin\{thebibliography\}|\\end\{document\}", core, maxsplit=1)[0]
    core = re.sub(r"\\begin\{acknowledgments?\}.*?\\end\{acknowledgments?\}", "", core, flags=re.S)
    core = re.split(r"\\(?:acknowledgments?|appendix)\b", core, maxsplit=1)[0]
    if r"\begin{table" in core or r"\begin{tabular" in core:
        raise ValueError("This manuscript counter expects no tables. Apply the APS table-row rule explicitly if added.")
    if "$" * 2 in core or r"\intertext{" in core:
        raise ValueError("An unhandled display or intertext needs manual row and word review.")
    return preamble, core


def display_rows(core):
    result = []
    for match in DISPLAY_RE.finditer(core):
        environment = match["env"] or r"\[\]"
        content = (match["rows"] or match["bracket"]).strip()
        labels = re.findall(r"\\label\{([^}]+)\}", content)
        if re.search(r"\\(?:begin\{(?:cases|[bpvBV]?matrix|array)\}|substack)", content):
            raise ValueError("A nested array needs manual APS row review.")
        # Line breaks in a split/aligned block still count as displayed rows.
        rows = 1 + len(re.findall(r"\\\\(?!\s*$)", content))
        before = core[:match.start()]
        wide = before.rfind(r"\begin{widetext}") > before.rfind(r"\end{widetext}")
        result.append({"environment": environment, "labels": labels, "rows": rows,
                       "columns": 2 if wide else 1, "equivalent": rows * (32 if wide else 16)})
    return result


def figure_data(root, core, gs):
    result = []
    all_images = list(IMAGE_RE.finditer(core))
    for number, figure in enumerate(FIGURE_RE.finditer(core), 1):
        found = list(IMAGE_RE.finditer(figure["content"]))
        if len(found) != 1:
            raise ValueError("The counter expects one precomposed figure file per figure float.")
        image = found[0]
        if re.search(r"(?:trim|viewport|height|angle)\s*=", image["options"] or ""):
            raise ValueError("A transformed graphic needs a manually measured aspect ratio.")
        asset = root / image["asset"]
        with fitz.open(asset) as figure_pdf:
            if len(figure_pdf) != 1:
                raise ValueError(f"Figure {asset} must be a single-page PDF.")
            page = figure_pdf[0]
            width, height = (round(n, 4) for n in (page.cropbox.width, page.cropbox.height))
            fonts = sorted({round(span["size"], 2) for block in page.get_text("dict")["blocks"]
                            if block["type"] == 0 for line in block["lines"] for span in line["spans"]})
        columns = 2 if figure["env"] == "figure*" else 1
        aspect = width / height
        data = {"figure": number, "file": image["asset"], "include_options": image["options"],
                "columns": columns, "source_cropbox_bp": [width, height], "aspect": aspect,
                "equivalent": 150 / aspect + 20 if columns == 1 else 300 / (0.5 * aspect) + 40,
                "nominal_font_sizes_pt": fonts, "sha256": sha(asset)}
        if gs:
            result_gs = run([gs, "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-sDEVICE=bbox", str(asset)])
            bbox = re.search(r"^%%HiResBoundingBox:\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)",
                             result_gs.stderr, re.M)
            if result_gs.returncode == 0 and bbox:
                x0, y0, x1, y1 = map(float, bbox.groups())
                data["ink_bbox_bp"] = [x0, y0, x1, y1]
        result.append(data)
    if len(all_images) != len(result):
        raise ValueError("An image outside an ordinary figure float needs manual review.")
    return result


def filtered_prose(core):
    # Keep captions, ordinary footnotes, all disclosure paragraphs, and inline math.
    core = DISPLAY_RE.sub("\n", core)
    core = IMAGE_RE.sub("", core)
    core = re.sub(r"~?\\cite\w*\*?(?:\[[^]]*\])*\{[^}]+\}", "", core)
    core = re.sub(r"\\label\{[^}]+\}", "", core)
    return re.sub(r"\\(?:ref|eqref)\{[^}]+\}", "1", core)


def count_tex(directory, name, preamble, core, texcount):
    if "nofootinbib" not in preamble:
        preamble = re.sub(r"(\\documentclass\[)", r"\1nofootinbib,", preamble, count=1)
    source = directory / f"{name}.tex"
    source.write_text(preamble + r"\begin{document}" + "\n" + core + "\n" + r"\end{document}", encoding="utf-8")
    result = run(["latex", "-halt-on-error", r"wordcount.tex\csname ?\endcsname"],
                 cwd=directory, input_text=source.name + "\n")
    log = directory / "wordcount.log"
    if result.returncode != 0 or not log.exists():
        raise RuntimeError("CTAN wordcount failed:\n" + result.stdout[-2500:] + result.stderr[-500:])
    text = log.read_text(encoding="utf-8", errors="replace")
    count = sum(bool(re.search(r"3[.]0863[35]", line)) for line in text.splitlines())
    if count == 0 and core.strip():
        raise RuntimeError("CTAN wordcount did not emit the expected markers.")
    data = {"wordcount_tex": count}
    if texcount:
        git_perl = Path(r"C:\Program Files\Git\usr\bin\perl.exe")
        executable = Path(texcount)
        command = [texcount]
        if len(executable.parents) > 3 and not shutil.which("perl") and git_perl.is_file():
            miktex_script = executable.parents[3] / "scripts" / "texcount" / "texcount.pl"
            if miktex_script.is_file():
                command = [str(git_perl), str(miktex_script)]
        alternative = run([*command, source.name], cwd=directory)
        if alternative.returncode == 0:
            data["texcount"] = {k: int(v) for k, v in re.findall(
                r"^(Words in text|Words in headers|Words outside text \(captions, etc\.\)|Number of math inlines): (\d+)",
                alternative.stdout, re.M)}
    return data


def reference_data(source, bib, bbl):
    keys = set(re.findall(r"@\w+\s*\{([^,]+),", bib))
    citations = {item.strip() for group in re.findall(r"\\cite\w*\*?(?:\[[^]]*\])*\{([^}]+)\}", source)
                 for item in group.split(",")}
    compiled = set(re.findall(r"^\s*\\bibitem\s*(?:\[.*?\]\s*)?\{([^}]+)\}", bbl, re.M | re.S))
    labels = Counter(re.findall(r"\\label\{([^}]+)\}", source))
    references = set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", source))
    return {"citations": sorted(citations), "compiled_bibitems": sorted(compiled),
            "missing_bib_keys": sorted(citations - keys), "missing_bbl_items": sorted(citations - compiled),
            "missing_labels": sorted(references - labels.keys()),
            "duplicate_labels": sorted(k for k, n in labels.items() if n > 1)}


def pdf_data(path):
    with fitz.open(path) as doc:
        pages = []
        for page in doc:
            text = page.get_text()
            forms = []
            for xref, _name, parent, _bbox in page.get_xobjects():
                if parent == 0:
                    file = doc.xref_get_key(xref, "PTEX.FileName")
                    if file[0] == "string":
                        forms.append(file[1])
            links = page.get_links()
            pages.append({"page": page.number + 1, "size_bp": [page.rect.width, page.rect.height],
                          "links": len(links), "figure_files": forms,
                          "invalid_internal_links": sum(link["kind"] == fitz.LINK_GOTO and
                                                        not 0 <= link.get("page", -1) < len(doc)
                                                        for link in links),
                          "figure_captions": re.findall(r"(?:FIG\.|Figure)\s+(\d+)\.", text),
                          "question_mark_references": text.count("??")})
    return {"file": path.name, "pages": len(pages), "sha256": sha(path), "page_details": pages}


def compile_messages(path):
    return [{"line": i, "text": line.strip()} for i, line in enumerate(read(path).splitlines(), 1)
            if re.search(r"^!|\bWarning\b|\b(?:Overfull|Underfull) \\[hv]box", line)]


def figure_sizes(figures, latex_log):
    for figure in figures:
        pattern = re.escape(figure["file"]) + r".*?Requested size: ([\d.]+)pt x ([\d.]+)pt"
        match = re.search(pattern, latex_log, re.S)
        if match:
            figure["placed_size_tex_pt"] = list(map(float, match.groups()))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--pdf-dir", type=Path, default=None, help="Directory containing main.pdf and supplement.pdf (defaults to --root).")
    parser.add_argument("--json", dest="output", type=Path, help="Write the audit data to this file.")
    parser.add_argument("--render", type=Path, help="Render all pages to this directory with Poppler.")
    parser.add_argument("--dpi", type=int, default=110)
    args = parser.parse_args()
    root = args.root.resolve()
    pdf_dir = args.pdf_dir.resolve() if args.pdf_dir else root
    build = root / "reproducibility" / "build"
    sources = {name: source_tree(root / f"{name}.tex") for name in ("main", "supplement")}
    preamble, core = strip_counted_body(sources["main"])
    displays = display_rows(core)
    figures = figure_data(root, core, shutil.which("gswin64c") or shutil.which("gs") or shutil.which("mgs"))
    figure_sizes(figures, read(build / "main.log"))
    cleaned = filtered_prose(core)
    with TemporaryDirectory(prefix="prl-words-") as folder:
        temp = Path(folder)
        texcount = shutil.which("texcount")
        prose = count_tex(temp, "prose-and-captions", preamble, cleaned, texcount)
        body_only = count_tex(temp, "prose-only", preamble, FIGURE_RE.sub("", cleaned), texcount)
    display_eq = sum(d["equivalent"] for d in displays)
    figure_eq = sum(f["equivalent"] for f in figures)
    total = prose["wordcount_tex"] + display_eq + figure_eq
    pdfs = {name: pdf_data(pdf_dir / f"{name}.pdf") for name in sources}
    bib = read(root / "references.bib")
    refs = {name: reference_data(source, bib, read(build / f"{name}.bbl")) for name, source in sources.items()}
    logs = {f"{name}.{suffix}": compile_messages(build / f"{name}.{suffix}")
            for name in sources for suffix in ("log", "blg")}
    result = {"scope": "APS PRL core estimate, including internal-review disclosures and all captions",
              "prose_including_captions": prose, "body_without_captions": body_only,
              "caption_wordcount_increment": prose["wordcount_tex"] - body_only["wordcount_tex"],
              "displays": displays, "display_equivalent": display_eq,
              "figures": figures, "figure_equivalent": figure_eq, "table_equivalent": 0,
              "estimated_total": total, "prl_limit": COUNT_LIMIT, "headroom": COUNT_LIMIT - total,
              "pdfs": pdfs, "reference_checks": refs, "compiler_messages": logs}
    formatted = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(formatted, encoding="utf-8")
    else:
        print(formatted, end="")
    if args.render:
        folder = args.render.resolve()
        folder.mkdir(parents=True, exist_ok=True)
        for name in pdfs:
            rendered = run(["pdftoppm", "-r", str(args.dpi), "-png", str(pdf_dir / f"{name}.pdf"), str(folder / name)])
            if rendered.returncode:
                raise RuntimeError(rendered.stderr or rendered.stdout)


if __name__ == "__main__":
    main()
