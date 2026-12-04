# REV-002 Supplement — Interpretation and verification

This supplement records the exact analytic threshold and numerical convergence.

The stationary condition is m^3 - m - h = 0. A local minimum requires -1 + 3m^2 > 0. The metastable branch ends where both conditions meet, giving m=±1/√3 and h=∓2/(3√3).

The numerical switching intervals at field step 0.004, 0.002, 0.001, and 0.0005 narrow toward the analytic thresholds. At h=0, the upward and downward sweeps retain opposite signs (approximately -1 and +1).

Important distinction:
- h=0 is the equal-free-energy coexistence point in this symmetric model.
- |h|=2/(3√3) is the local-stability-loss threshold in the homogeneous mean-field model.
- A finite, noisy, spatially extended material may nucleate before the mean-field spinodal; this experiment does not predict a real sample's switching field.

Conclusion: a state can reverse after passing a boundary, but the boundary is path-dependent. This is a counterexample to any universal model in which the current external condition alone uniquely determines the reversal boundary.
