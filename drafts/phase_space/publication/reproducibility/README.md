# Reproducing the review package

Run commands from the **publication** directory in PowerShell. The frozen research objects are local to the package. This is a working draft. Historical statements about deposit and author confirmation describe the original review copy.

## Final substantive revision

Run these commands from the publication directory. Rebuild PDFs before refreshing the layout report. The delivery checker compares the shipped PDFs to the recorded review snapshot. Recompiled PDF metadata can change the hashes even for identical content.

~~~powershell
python reproducibility/figures/make_figures.py
& 'C:/Program Files/Wolfram Research/WolframScript/wolframscript.exe' -file verification_logs/final_revision/identities.wl
& 'C:/Program Files/Wolfram Research/WolframScript/wolframscript.exe' -file verification_logs/final_revision/edge_cases.wl
python reproducibility/build_paper.py
python reproducibility/check_layout.py --json reproduced-layout.json
~~~

The 22 finite-defect calculations supplement the original 244 asymptotic-scale points. [Final report](../FINAL_REVISION_REPORT.md) · [Error-controlled data](figures/data/fig2_experimental_scale.csv) · [Proof supplement](../supplement.pdf)

## Read and rebuild

- Read the [Letter](../main.pdf), [derivations](../supplement.pdf), [registry](../theorem_registry.md), and [figure methods](figures/README.md).
- Use the bundled source copies when rerunning. An original source filename in a proof record refers to the corresponding object under frozen_sources/; the [manifest](../source_manifest.json) maps it to its workspace path and SHA-256.
- Build the English PDFs with MiKTeX or an equivalent working TeX installation providing pdflatex, REVTeX 4.2, its APS BibTeX styles and bibtex. The build script works in temporary directories, retains transcripts and writes each PDF only after successful passes.
- The [layout check](layout_and_length.md) gives the APS length estimate, exact score components and the delivered PDF hashes. Compilation of TeX may change PDF metadata; text, graph data and rendered content are more useful than bit identity for a rebuild.

~~~powershell
python reproducibility/build_paper.py
python reproducibility/check_layout.py --help
python reproducibility/merge_theorem_registry.py
~~~

## Original checks and independent checks

Use the source-run Python environment in [environment.json](../verification_logs/source_runs/environment.json). NumPy, SciPy and PyTorch are used by the relevant scripts; the saved-endpoint run documents its accelerator. The rerunner records exit codes and makes isolated copies for programs that write outputs. Write repeat logs under a new name to retain the shipped evidence.

~~~powershell
python reproducibility/rerun_sources.py --source frozen_sources --logs verification_logs/replay
python reproducibility/rerun_sources.py --source frozen_sources --logs verification_logs/midpoint_repeat --only midpoint.wl midpoint_certificate.py midpoint_quadratic.py
$wlExe = 'C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe'
& $wlExe -file verification_logs/convention_audit.wl
& $wlExe -file verification_logs/coherent_audit/audit.wl
& $wlExe -file verification_logs/loss_audit/independent_loss.wl
& $wlExe -file verification_logs/cutoff_audit/cutoff_audit.wl
~~~

[Original run ledger](../verification_logs/source_runs/SUMMARY.md) · [Independent proofs and scope](../mathematical_audit.md)

## Figures

From publication, run the script below. Its defaults resolve the bundled figure and data locations relative to the script. Install the Python libraries identified in the [figure README](figures/README.md) and use its option flags for a separate output directory. The signed Wigner sections and the cutoff curve are analytic evaluations; the full finite-state ratios in Fig. 2 also require numerical integration. The CSVs and parameter/error JSON are shipped locally.

~~~powershell
python reproducibility/figures/make_figures.py
& $wlExe -file reproducibility/figures/verify_figures.wl
~~~

## Original freeze and review history

The public manifest contains 38 research files. The first command verifies the snapshot and reports later changes to the two coherent_uniform files in the sibling notes. The one-line alternative verifies the frozen copy alone.

~~~powershell
python reproducibility/freeze_sources.py --compare-current
python -c "import hashlib,json,pathlib; p=pathlib.Path.cwd(); j=json.loads((p/'source_manifest.json').read_text(encoding='utf-8')); assert all(hashlib.sha256((p/r['frozen']).read_bytes()).hexdigest()==r['sha256'] for r in j['files']); print(len(j['files']), 'frozen files verified')"
~~~

The [source comparison](../source_versions.md) describes independent XeLaTeX rebuilds of the historical Chinese notes; these additionally used the fonts named in those sources. The [round-one snapshot](../peer_review/round1_snapshot) and [referee responses](../peer_review/responses.md) are retained for provenance. Compile the current sources to reproduce the delivered paper.

For the shipped files, the release check below verifies the frozen SHA-256 values, registry and source-run counts, page counts, reviewer reports, displayed-data count, delivered PDF hashes, and local Markdown paths. Use it on an unmodified review package; a regenerated PDF may have different metadata and bytes.

~~~powershell
python reproducibility/merge_theorem_registry.py --check
python reproducibility/verify_delivery.py
~~~

The per-claim registry preserves original relative path names in JSON. The merger and Markdown use the frozen package copies when resolving those references.