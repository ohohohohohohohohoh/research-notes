# Private F19 certificate bundle · 23 December 2026
Verified result: every one-mode state with finite Husimi area T has J/T < 1.119172014, where J is the phase-space Wigner L¹ norm. Coherent states have ratio 1. The result is an upper bound, NOT the all-state sharp constant and NOT a violation of constant 1. No external publication has occurred.

Start with F19_GLOBAL_1119172014.md for the complete derivation and exact physical normalizations. TWO_ANGLE_PARITY_CURVATURE.md proves the stronger radial-slice chord in detail (its earlier standalone heat constant is superseded here). TOWNES_SHARP_HEAT_CERTIFIED.md establishes the improved heat coefficient by an independent enclosure of the ground-state mass. Original state identities and classical primary references are linked in the proof.

Reproduce locally with Node.js (no package installation, no network):
    node townes_mass_interval.js
    node verify_F19_combined_bound.js

Both programs are deterministic with outward BigInt arithmetic. The first checks the shooting bracket and positive partial radial mass on [0,6]. The second checks the final formula and printed bound. Diagnostic decimal printouts are not proof inputs. Both were executed on the user's computer; the Townes shooting was independently audited and rerun.