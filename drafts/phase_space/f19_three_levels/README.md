# A three-quarter bound for the first three Fock levels

[English proof (PDF)](qutrit-note.pdf) · [LaTeX source](qutrit-note.tex) · [Subdivision certificate](certificate/direct.txt) · [File checksums](SHA256SUMS.txt)

This working note gives a computer-assisted proof of the [F19 three-level target](https://openquantumproblems.com/p/F19) for arbitrary pure and mixed states on the span of Fock levels 0, 1 and 2. For a trace-one state in this single-mode subspace the claim is

$$
\|W_\rho\|_1-1 \le \frac{3}{4}\left[\frac{1}{8\pi}\left(\int_{\mathbb R^2}\sqrt{Q_\rho(r)}\,dr\right)^2-1\right].
$$

Equality holds only at the vacuum. Arbitrary complex superpositions are included. The proof makes no optimality claim.

## Reproduce the direct proof

Run these commands **from the package root** with a 64-bit Python interpreter and a C compiler supporting signed 128-bit integers, checked signed overflow and the Clang builtins used here. The direct replay uses only the Python standard library, including ctypes. Python 3.12.7 with Zig 0.14.1 as the Clang driver was tested on 64-bit Windows.

~~~powershell
zig cc -std=c11 -O3 -ftrapv -Wall -Wextra -shared certificate/kernel.c -o certificate/kernel.dll
python -B certificate/verify.py --simple --jobs 4 --save run/direct
~~~

If Zig is installed as a Python package, replace the initial zig with python -m ziglang. For Linux with Clang the corresponding commands below are provided for convenience. The Linux build was not tested here.

~~~sh
clang -std=c11 -O3 -ftrapv -Wall -Wextra -shared -fPIC certificate/kernel.c -o certificate/kernel.so
python3 -B certificate/verify.py --simple --jobs 4 --save run/direct
~~~

The required option **--simple** runs the direct theorem. The only accepted analytic tag is V for the vacuum neighborhood. The program must exit successfully, print PASS and produce summary.json plus margins.csv. Reduce --jobs if memory is limited. A crashed worker, including an integer overflow trap, fails verification. Only printed approximations use floating point. The final comparisons use exact fractions. Check the summary against [the reference](logs/direct/summary.json). No output log is used as input to the proof.

| Quantity | Expected |
|---|---:|
| Internal nodes | 4,768 |
| Ordinary leaves | 33,319 |
| Vacuum leaves | 63 |
| All leaves | 33,382 |
| Strict vertex comparisons | 266,552 |
| Failures | 0 |

The minimum is attained for the certificate test M2 at path 01.0000444446, vertex 7. Its exact value is in the note. The CSV records the smallest residual and a minimizing vertex for every ordinary leaf. Analytic leaves use the vacuum argument on page 2. For independent inspection, each path begins with chart and side, then one digit per subdivision. Children and vertices are numbered 0 to 7 by lexicographic signs on B, X, Y, with the negative sign first. A minus sign on the mesh number selects polar cells. The tree digest in the summary uses ASCII and LF line endings.

The reference SHA-256 of margins.csv after converting CRLF to LF is `3d25fd74545b20729ef32b34dcf9954a907eab82851408ffa2196453ed654a6b`.

## What must be checked

1. Read pages 1 and 2 for the normalized observables, chart symmetries, convexity argument, the vertex inequalities and the vacuum neighborhood.
2. Read pages 3 and 4 alongside [weights.py](certificate/weights.py), [kernel.c](certificate/kernel.c) and [verify.py](certificate/verify.py). The proof uses outward one-dimensional moments, integer Bernstein enclosures, the support disk test and rational leaf tests. The tree [direct.txt](certificate/direct.txt) supplies only suggested partitions and mesh choices. The checker reconstructs geometry and every numerical inequality.
3. No adaptive search or unverified floating-point test is required. The trusted computing base includes the checker, the compiler, the Python runtime and the machine. There is no claim of formal verification or external peer review.

## Optional diagnostics

~~~powershell
python -B certificate/test_kernel.py certificate/kernel.dll
python -B certificate/crosscheck.py
wolframscript -file certificate/audit.wl
wolframscript -file certificate/interpolation.wl
~~~

The first test rejects eight invalid inputs and checks 94,500 feature values at rational nodes. The second recomputes two selected tight vertex tests using the defining polynomial at rational nodes, exact inversion of the tensor interpolation matrix, a separate support construction and exact subdivision averages. It shares the one-dimensional tables with the main checker. The Wolfram scripts check analytic identities and the interpolation matrix. These diagnostics supplement the exhaustive replay.

For a second build on Windows, use the following flags and repeat the replay with the new library. The two tested builds gave identical summary and per-leaf files.

~~~powershell
zig cc -std=c11 -O2 -Wall -Wextra -fsanitize=undefined -fsanitize-trap=all -shared certificate/kernel.c -o certificate/checked.dll
python -B certificate/verify.py --simple --jobs 4 --lib certificate/checked.dll --save run/checked
~~~

## Provenance

The note adapts earlier box estimates from this repository, credited on page 1. The proof here uses only the three-level polynomial representation, an analytic vacuum estimate and the included finite certificate. It is independent of [the local result in issue 183](https://github.com/jpbruneton/open_quantum_problems/issues/183). OpenAI Codex assisted with the mathematical argument, implementation, testing and writing. Wolfram Language was used for supplementary symbolic checks. This is an AI-assisted working draft pending external review.
