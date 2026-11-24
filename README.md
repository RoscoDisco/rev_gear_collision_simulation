# Gear mounting analysis

## Interactive results dashboard

Open [results_site/index.html](results_site/index.html) in a browser after cloning or downloading the repository. The dashboard includes an animated mounting viewer, phase heatmaps, CAD comparison, compliance envelopes and backlash sensitivity. It uses embedded archived display data and requires no Python installation or external libraries. GitHub's file viewer shows source, not the rendered page. No public GitHub Pages deployment is configured.


Preliminary geometric feasibility study of off-axis mounting of two identical 36-tooth spur gears, using ideal involute profiles and a planar section of a supplied MISUMI CAD STL (GEFBG0.5-36-2-10-W7-H14).

## Assumptions

- Module 0.5 mm, nominal pressure angle 20°, pitch diameter 18 mm, nominal seated centre distance 18 mm.
- Estimated horizontal offset 10 mm; vertical offset 14.9666 mm; angle 33.749° from vertical.
- Upper gear translates vertically down towards the fixed lower gear. Remaining distance before seating is s, so mounting progresses from s = 1.188865 mm to zero.
- Identical gears, parallel shafts, aligned faces and rigid bodies. CAD outline is the largest loop of a mid-face section, converted from metres to mm. Bore/hub details are not collision-tested.
- The nominal model uses zero backlash unless explicitly varied; the CAD model uses the STL as supplied. Real backlash, tolerances and actual assembly centre positions are not measured.
- Phase is measured relative to the line of centres with a half-tooth offset between gears. Each gear repeats every 10°; correctly phased configurations use opposing phase increments.

## Archived numerical results

| Metric | Ideal model | CAD section |
|---|---:|---:|
| Correctly phased peak overlap, worst (mm²) | 0.079605 | 0.070760 |
| Correctly phased collision-free paths | 0/100 | 0/100 |
| Arbitrary-phase collision-free paths | 0/1600 | 0/1600 |

The compliance sweep of 40 nominally phased configurations gives worst sampled local corrections of approximately 1.1341° lower-gear rotation or 0.1584 mm lower-gear horizontal movement away from the upper gear. These are alternative estimates, not simultaneous requirements. A separate script checks candidate continuous correction schedules. The bisection search assumes a suitable collision-free bracket and approximately monotonic feasibility within it; it is not a proof of minimum global compliance or continuous collision-free motion. Preliminary allowances discussed were 1.5–2° rotation or 0.25–0.30 mm lateral freedom for pre-aligned gears, subject to verification.

## Reproduce

Python 3.11+ recommended. From this directory:

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python gear_phase_analysis.py
python gear_bias_test.py
python cad_gear_analysis.py
python plot_gear_phase.py
python plot_cad_gear.py
python gear_compliance_calc.py
python gear_compliance_check.py
```

Place the original supplied STL, renamed to GEFBG0.5-36-2-10-W7-H14.stl, in the repository root before running CAD scripts. STL coordinates are assumed to be metres. Full sweeps may take several minutes. Scripts write results into their own directory. The original ZIP bundle supplied in the chat contains the STL, archived NPZ arrays and plots; these binary files may need to be copied locally.

## Files

- gear_phase_analysis.py: ideal involute model, independent and nominally aligned phase sweeps, backlash sensitivity.
- gear_bias_test.py: biased phasing/backlash checks.
- cad_gear_analysis.py: STL section extraction, geometry comparison and phase sweeps.
- gear_compliance_calc.py: sampled rotational/lateral corrections using bisection.
- gear_compliance_check.py: candidate continuous correction schedule checks.
- plot_*.py: reproducible figures from saved results.
- NPZ outputs: p, pp = phase in degrees; s, ss = remaining travel in mm; A, B = intersection area in mm²; R = rotation in degrees; D = lateral motion in mm; outline = section coordinates in mm.

## Limitations

Geometric overlap is not physical penetration, contact force, torque, deformation or an experimentally validated assembly result. Sampling is discrete and the fast intersection code clips to a local gear sector. Verify section choice, clipping, phase convention and actual dimensions before using for design sign-off. The STL is tessellated nominal CAD, not metrology. Compliance calculations assume the lower gear can move as commanded and ignore friction, actuation and spring dynamics. They are not a safety validation. No software or CAD redistribution license is assigned.
