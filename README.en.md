# Research notes

[Browse 16 research topics and reproduction packages](RESEARCH_INDEX.md) · [Wigner negativity and Husimi Q-function reproduction](drafts/phase_space/publication/reproducibility/README.md)

[中文目录](README.md) · [Reproduction log](REPRODUCING.md) · [File checksums](SHA256SUMS)

**Working drafts.** These notes include conjectures, counterexamples and numerical evidence alongside analytical arguments. Some preparation and checking involved AI assistance. Simulated reviews are internal exercises. No claim of publication or independent peer review is made.

Wenrui Ma’s [quantum optics page](https://wenrui-ma-quantum-optics.wenruima247.chatgpt.site/) links to two working manuscripts with abstracts, PDFs, BibTeX and reproduction files.

- [Counting exact dark outputs of a fixed beam splitter](https://wenrui-ma-quantum-optics.wenruima247.chatgpt.site/beam-splitter/)
- [Universal Scaling and Singular Limits of Wigner Negativity Near Coherent States](https://wenrui-ma-quantum-optics.wenruima247.chatgpt.site/wigner-negativity/)

In both reproduction packages, the MIT License covers original code and CC BY 4.0 covers original data and documentation. These licenses exclude the manuscripts and supplemental proofs. Most project guides are in Chinese.

## Optics and measurement

- [Counting exact dark outputs of a fixed beam splitter](drafts/optics/beam_splitter_zeros/manuscript.pdf) · [Files](drafts/optics/beam_splitter_zeros/)
- [Guaranteed range with phase and calibration errors](drafts/optics/phase_unwrapping/MANUSCRIPT.md) · [Files](drafts/optics/phase_unwrapping/)
- [Minimum phase shifts under hard clipping](drafts/optics/structured_light/frame_limit.pdf) · [Files](drafts/optics/structured_light/)
- [When does one-bit imaging lose discrimination power?](drafts/optics/one_bit_imaging/one_bit_photon_order.pdf) · [Files](drafts/optics/one_bit_imaging/)
- [Thermal counting and coherent perfect absorption](drafts/optics/thermal_cpa/research_note.pdf) · [Files](drafts/optics/thermal_cpa/)
- [Directional emission and photon distillation bounds](drafts/optics/optical_bounds/定向发射极限与光子蒸馏上界.pdf) · [Files](drafts/optics/optical_bounds/)

## Quantum phase space

- [Near-coherent scaling laws for Wigner negativity and the Husimi half-order deficit](drafts/phase_space/publication/main.pdf) · [Files](drafts/phase_space/publication/)
- [Eleven companion notes on variations, truncation and loss](drafts/phase_space/wigner_husimi/coherent_uniform.pdf) · [Files](drafts/phase_space/wigner_husimi/)

## Lattice models and non-Hermitian transport

- [Chern bounds and the fixed-hybridization shell-14 calculation](drafts/lattices/chern/verify_chern_bound.wl) · [Files](drafts/lattices/chern/)
- [Counterexamples for the union over open-boundary geometries](drafts/lattices/amoeba/amoeba_shape_union_finite_min.wl) · [Files](drafts/lattices/amoeba/)
- [Dimension thresholds for a single point defect](drafts/lattices/point_defect/单点缺陷束缚态的维数阈值.pdf) · [Files](drafts/lattices/point_defect/)
- [Random bridges and eigenstate concentration](drafts/lattices/skin_bridge/skin_bridge_intensity.png) · [Files](drafts/lattices/skin_bridge/)
- [Renewal clocks and nonreciprocal transport](drafts/lattices/renewal_transport/退相干时钟与非互易输运.pdf) · [Files](drafts/lattices/renewal_transport/)

## Tensor geometry, computation and robotics

- [Matching overlapping action chunks on D3IL Avoiding](drafts/computation/action_chunk_stitching/certificate.json) · [Files](drafts/computation/action_chunk_stitching/)
- [A field guide to tensor geometry and higher-order statistics](drafts/computation/tensor_geometry_atlas/output/pdf/tensor_geometry_field_guide.pdf) · [Files](drafts/computation/tensor_geometry_atlas/)
- [Resource bounds for neural architectures](drafts/computation/tensor_limits/extended/output/pdf/neural_architecture_bounds.pdf) · [Files](drafts/computation/tensor_limits/)

## Checking the snapshot

Run `python scripts/verify.py --quick` from the repository root with Python 3.10 or later. The checksums, beam splitter certificate and offline unit tests need only the standard library. The full experiments have additional dependencies. Run them in a disposable copy.

The public snapshot omits model weights, routing indices and their set projections, audio files and raw third-party datasets. The sound synthesis code is included. Earlier packing instructions may describe a different set of files. The [MIT license](drafts/optics/beam_splitter_zeros/LICENSE-code.txt) covers the original beam splitter scripts. No repository-wide license is added.
