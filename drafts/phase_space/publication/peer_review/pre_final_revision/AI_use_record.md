# AI use and human verification record

**Status as of 2 December 2026.** This is an internal author-review record prepared in accordance with APS policy on the appropriate use of AI tools ([APS AI policy](https://journals.aps.org/authors/appropriate-use-ai-tools)). No material has been submitted to a journal or circulated externally.

## Substantive AI involvement across the research lifecycle

AI systems were used substantively across mathematical research, computation, verification, visualization, and writing—**not** merely for language polishing. Three AI-assisted stages are recorded:

| Stage & tool | Scope of AI assistance | Verification & limitations |
|---|---|---|
| 1. Historical research archive (`wigner_husimi`, Nov–Dec 2026) | Initial conjecture exploration, counterexample searches, variational calculations, proof drafts in nine TeX notes, and Mathematica/Python scripts. | Original prompt logs and exact model/version transcripts for the historical archive were not preserved; every historical file is hashed in [source_manifest.json](../../source_manifest.json) and its 22 script entry points were re-executed in [verification_logs/source_runs/SUMMARY.md](../../verification_logs/source_runs/SUMMARY.md). |
| 2. Audit & initial package (OpenAI Codex, GPT-6 family including GPT-6.2-sol) | Source screening, theorem registry (`theorem_registry.json`), value-plane Green comparison and mixed-state purification audits, correction of two local errors in loss notes, public literature synthesis, initial `main.tex`/`supplement.tex` drafting, figure scripts, and simulated review Rounds 1–2. | Separate Codex instances audited proofs and ran symbolic checks, but shared a model family and initial workspace. |
| 3. Narrative restructuring, verification & review (Google Antigravity, Gemini models) | Restructuring `main.tex` into a self-contained 6-section PRL Letter under the 600-character abstract and 3,750-word limits, unifying mode-number notation (`M -> s`) in [coherent.tex](supplement_parts/coherent.tex), adding explicit schematic labels and $X,Y$ coordinates in [make_figures.py](../../reproducibility/figures/make_figures.py), upgrading Chinese supervisor materials, and executing independent multi-agent simulated peer review Rounds 3–4. | Visual PDF/figure inspections, CTAN `wordcount.tex` checks, and Wolfram `verify_figures.wl` (23/23 passes) were executed; simulated reviews do not substitute for human refereeing or journal peer review. |

## Specific tasks performed with AI assistance

1. **Conjecture formulation & counterexample testing:** Exploring the half-order Gagatsos conjecture, testing low-photon and two-level Fock witnesses, and checking non-integrable Wigner examples.
2. **Proof derivation & repair:** Structuring the distributional Green-function comparison, Fejér polynomial approximation, input/output loss scaling, mixed-state purification, and centered Fock-cutoff bounds in [supplement.pdf](supplement.pdf).
3. **Programming & numerical verification:** Writing and running Python and Wolfram Language scripts for figure generation ([make_figures.py](../../reproducibility/figures/make_figures.py)), figure identity verification ([verify_figures.wl](../../reproducibility/figures/verify_figures.wl)), PRL word-equivalent checking ([check_layout.py](../../reproducibility/check_layout.py)), and package integrity checks ([verify_delivery.py](../../reproducibility/verify_delivery.py)).
4. **Literature synthesis & writing:** Cross-checking public arXiv/journal references in [references.bib](references.bib), drafting English and Chinese reports, and preparing simulated referee evaluations.

## Mandatory human responsibilities (pending)

An AI tool cannot serve as an author or assume scientific accountability. Before any external submission, the human principal investigator and co-authors must:

1. Independently re-derive and sign off on every mathematical proof in [supplement.pdf](supplement.pdf) (especially the distributional Green comparison, uniform loss linearization, mixed-state purification, and centered cutoff bounds).
2. Verify all literature attributions, novelty statements, and priority claims with institutional database access.
3. Supply real author names, affiliations, contributor roles, funding sources, conflict-of-interest declarations, and a permanent public data-availability URL.
4. Complete the APS submission AI-disclosure questionnaire and finalize the `AI Use Disclosure` section in [main.tex](main.tex) to reflect actual human direction and verification.
