# Timing addendum: when must the camera acknowledge a loss?

**Wenrui Ma, 23 December 2026. Preliminary computational result; AI-assisted.** This addendum keeps the model, three stored phase templates, seven exposure slots and variance objective of the main note. Only the time the controller receives the missing-frame flag changes. A lag of one means the very next template was already committed before the loss was known; a lag of zero permits changing the next template.

| Additional committed slots | Optimal worst directional quadrature variance / single-frame variance |
|---:|---:|
| 0 | [0.562271651176, 0.562271651177] |
| 1 | [0.564178285201, 0.564178285202] |
| 2 | [1.666666666666, 1.666666666667] |
| 3 or more | Not uniformly identifiable in seven slots |

**Interpretation.** Within this model, a one-frame control delay barely affects the optimal variance; a two-frame delay makes the seven-shot design noisier in its worst case than the best fixed nine-shot design (0.915600). With three additional irrevocably queued patterns no seven-shot policy guarantees identification after every single loss. This is a design threshold for this capture protocol, not a measured real-time or photon saving. Benchmarking the camera's actual acknowledgement and projector queue depth is therefore more informative than assuming feedback must be instantaneous.

**Why the finite search is complete.** Every deterministic policy has a seven-template no-loss path. For each possible erased slot it must follow that same path until the notification can affect a decision. After notification the single adversarial loss has already been used, so any completion can be optimized independently. The verifier enumerates all 3^7 no-loss paths, takes the maximum over the no-loss outcome and the seven optimized failure branches, and finally minimizes over paths. Interval arithmetic and exact integer square roots are as in the main note. This proof and program concern causal deterministic erasure-based choices. Run `python lag_check.py` alongside `certify.py`. No instruments or real data were used.
