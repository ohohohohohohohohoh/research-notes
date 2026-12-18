# Internal simulated review and author-side response log (Rounds 1–4)

No report here is correspondence with APS. Rounds 1–2 audited the initial package built by OpenAI Codex (`round1_snapshot`); Rounds 3–4 audited the restructured 6-section PRL manuscript, unified `s`-mode supplement, and updated figures (`round3_snapshot` and final build) using independent `research` subagents (`Reviewer A`: mathematical analysis; `Reviewer B`: CV quantum information & optics; `Reviewer C`: PRL editor). The reviewers do not substitute for human co-authors or external journal referees.

## Archive links

- Round 1–2 (initial package): [round1_snapshot](round1_snapshot) · [A1](A_round1.md) · [A2](A_round2.md) · [B1](B_round1.md) · [B2](B_round2.md) · [C1](C_round1.md) · [C2](C_round2.md)
- Round 3–4 (restructured PRL manuscript & figures): [round3_snapshot](round3_snapshot) · [A3](A_round3.md) · [A4](A_round4.md) · [B3](B_round3.md) · [B4](B_round4.md) · [C3](C_round3.md) · [C4](C_round4.md)

## Round 1–2 summary (initial package)

| Referee comments | Change implemented | Disposition |
|---|---|---|
| A-M1, B-M4 · Wigner integrability & mixed states | Specified finite-defect domain; added vector-valued purification bound $\lVert W_\rho\rVert_1\le 2^s A^2$ and overlap maximum attainment. | Closed in Round 2 |
| A-M2, B-O1, C1/C4 · prior attribution | Credited Gagatsos (`N<=D`, `(1+N)/(1+D)`), Kenfack–Życzkowski, Cahill–Glauber, and Mogilevtsev–Tyc–Korolkova; kept global conjecture open. | Closed in Round 2 |
| A-M3–M5, B-M1–M7, C2–C7 · conventions & figures | Documented trace-one vs projective defect, separated `B_in`/`B_out`, clarified open cutoff intervals, and rebuilt initial 4+12 page PDFs. | Closed in Round 2 |

## Round 3–4 summary (restructured 6-section PRL manuscript)

| Round 3 finding | Revision implemented before Round 4 | Round 4 disposition |
|---|---|---|
| A-F1, B-F2, B-M2 · 7 residual `M` symbols in `coherent.tex` | Replaced all 7 residual `M` occurrences (`-2^MA(f)`, `1+Mt`, `1+Mt^2`, `P_s(t)=Mt+...`) with `s`; confirmed 0 residual mode-number `M` across `coherent.tex`. | Closed ([A4](A_round4.md), [B4](B_round4.md)) |
| A-F2, B-F1 · two-level witness Fock coefficient & feasibility in `main.tex` | Corrected `main.tex` (Result II and Discussion) to $h_t(z)=t\,z^{2k}/(2^k k!)$, i.e., $\propto\ket{0}+t\,2^{-k}\sqrt{\binom{2k}{k}}\ket{2k}$ with $t=\delta/3$ and $k=\lceil L+L^{3/4}\rceil$ ($L=\ln(1/t)$), matching `loss.tex` and ensuring $\mathcal{D}(\rho)=2t+o(t)<\delta$. | Closed ([A4](A_round4.md), [B4](B_round4.md)) |
| A-M1, A-M2, B-M1, B-M3, C-F2, C-M1 · Wigner measure switch, `B_s` vs `\widehat B_s`, and `Proof mechanisms` readability | Defined $\widetilde{W}_f$ relative to $\dd V=(4\pi)^s\dd\mu$, $\widetilde{\mathcal{N}}(1+h)=[1+m(h)]\mathcal{N}(\psi)$, $I_1(h)$, $I_\eta(h)$, and the quadratic pointwise bound $|\widetilde{W}_h|\le(2\pi)^{-s}m(h)$; expanded geometric/physical explanation of $\langle|\cos\theta|\rangle=2/\pi$, radial $\mathrm{Gamma}$ tails, and integrable-overlap ($\mathcal{F}^1_s$) continuity; reconciled $\widehat B_s(\delta)$ and $B_s(\delta)=\widehat B_s(\delta/(1+\delta))$ plus $D_0\le d\le 2\delta$ in `coherent.tex`. | Closed ([A4](A_round4.md), [B4](B_round4.md), [C4](C_round4.md)) |
| A-M3, B-M4 · `M=M(\delta)` quantifier & mixed-state FNT v3 bridge | Added explicit $M=M(\delta)\in\mathbb{N}_0$ quantifier in `main.tex` and `loss.tex`; explicitly connected FNT v3 Theorem 3 & Remark 12 (general density-operator Husimi transforms) to proof Eq. (36) in `loss.tex`. | Closed ([A4](A_round4.md), [B4](B_round4.md)) |
| B-M5, B-M6, C-M2–M5 · citations, wording, figure axes, and float warnings | Cited `ChabaudMarkhamGrosshans2020`, `Lee1991`, `LutkenhausBarnett1995`, and Gagatsos's global factor-2 bound; contrasted fixed-origin vs centered cutoffs; revised `verified` to `enclosed double-precision` and softened Result III convergence wording; unified `\ln` and `\pi\mathcal{N}(\mathcal{L}_\eta\rho)/(2\mathcal{D}_{\rm in})` on figures; eliminated all `float is stuck` warnings; aligned `AI_use_record.md` (3 stages) with `main.tex`. | Closed ([B4](B_round4.md), [C4](C_round4.md)) |
| C-F1 · human authorship, data URL, conflicts, and final verification sign-off | Retained explicit internal-review placeholders and `NOT READY FOR SUBMISSION` status pending human PI verification and declarations. | Open human blocker ([blocking_issues.md](../blocking_issues.md)) |


## Post-Round-4 investigator reading (no new simulated round)

| Investigator comment | Change implemented | Disposition |
|---|---|---|
| Truncation obstruction written with $\le 1$ | Changed to the strict $\limsup M/L_\delta<1$ in *Proof mechanisms*, consistent with Result III ($c=1$ open). | Closed |
| "Result I/II/III" back-references had no anchors | Added explicit `Result I`–`Result III` headings in *Main results*. | Closed |
| Redundant AI notes in figure captions | Removed from all three captions; the *AI Use Disclosure* is unchanged. | Closed |
| Dense notation in *Proof mechanisms* paragraph 2 | Rewritten in physical coordinates ($W_\psi$, $\mathcal N(\psi)$); conversions left to Sec. S1. | Closed |
| Supplement: missing $\mathrm{d}\mu(v)$, residual $\Phi(s)$, mixed `\log`/`\ln`, $\Psi/H$ vs $\psi/J_h$, old $B(\delta,\eta)$/$B_M(\delta,1)$, repeated lemmas, no numbering | All fixed; supplement now has 10 `S`-numbered pages (Secs. S1–S3, Theorems S1–S4, Lemmas S1–S4, Corollaries S1–S2, Eqs. (S1)–(S28)). | Closed |
| $\eta_0>1/2$ global theorem in the Supplement but absent from the Letter | Promoted Corollary S2 into Result II and the Conclusion (the recommended option). | Closed |
| Replace "Internal review draft" / "Pending" placeholders | Requires real author data. | Open human blocker ([blocking_issues.md](../blocking_issues.md)) |
