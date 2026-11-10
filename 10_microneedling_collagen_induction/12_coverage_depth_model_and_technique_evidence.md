# Coverage and skin-depth lab: equations, evidence and limits

*October 14, 2026. [Open the interactive lab](coverage_depth_visualizer.html). This is an operator-training geometry model, not a model of optimal injury, treatment efficacy or complication probability.*

## What “amount of skin affected” can mean

The tool distinguishes **selected area**, **needle attempts**, **estimated projected channel footprint**, **repeat-hit footprint**, and **mean modeled channel fraction across a layer**. None directly measures inflammation, removed tissue, cell death, collagen response or pigment improvement. Needling displaces tissue; counting a cylindrical channel as permanently destroyed skin would be misleading.

A whole-face mask can be swept while only a fraction of its surface lies inside projected needle channels. Conversely, repeated tracks can concentrate many attempts in a small area. Face drawings exclude eyes and lips and identify selected regions, but are not calibrated 3D facial measurements. Measure or otherwise justify the area when using the model to analyze a recorded session.

## Inputs and governing equations

| Symbol | Meaning | Unit |
|---|---|---|
| A, F | Selected swept area and reference facial area | cm² |
| P, T, d | Complete area sweeps, elapsed time, contact duty | dimensionless, seconds, fraction |
| v, W, o | Hand translation, effective swath width, lane overlap | cm/s, cm, fraction |
| n, f, q | Needles per stroke, loaded stroke frequency, assumed penetrating-event fraction | count, Hz, fraction |
| δ, s | Effective circular channel diameter and dispersion discount | µm, dimensionless |
| L, l, h | Nominal depth and assumed actual/nominal bounds | mm, ratios |

Effective sweep rate R = v·W·(1−o), in cm²/s. Width input is converted from mm to cm. In **pass-controlled mode**, contact time τ = P·A/R and elapsed time T = τ/d. In **time-controlled mode**, τ = T·d and equivalent sweeps P = τ·R/A. Passes and time therefore cannot be independent multipliers. A two-direction pattern must be recorded according to the complete-area sweep definition, not counted once as a pattern and again as separate passes.

Attempted needle events N = n·f·τ. Modeled penetrating events = N·q; event density D = N·q/A. Nano tips are excluded from this steel-needle model, and nominal depth zero yields zero modeled channels. Zero output does not certify absence of every biological effect.

Channel projected area a = π(δ/20000)² cm². Under **independent, uniformly distributed random sites**, λ = D·a·s; unique projected footprint C = 1−exp(−λ). The fraction with two or more hits is 1−exp(−λ)(1+λ). These are fractions of points, not fractions of needle events. Multiplying A·C gives projected channel-union area. Multiplying C by A/F gives the footprint fraction of the reference face. The selected mask A/F is not a measured swept-area fraction; particularly below one equivalent sweep, uniform placement across A can overstate spatial spread.

The dispersion factor s is an explicitly **phenomenological sensitivity discount**, not a measured fraction of fresh sites or a validated correction for real tracks. Regular arrays, coincident tracks and repeated strokes violate independent placement. A lower factor demonstrates model sensitivity, but cannot quantify the actual overlap without spatial measurement. Raw summed channel area N·q·a can exceed A; the modeled union remains bounded by A.

## Depth and layer integration

Actual channel depth is assumed **uniformly distributed** on [L·l, L·h]. The probability of reaching a depth z is 1 below the lower bound, decreases linearly between bounds and is zero above the upper bound. For equal bounds it becomes a single deterministic depth. At z, C(z) = 1−exp[−λ·Pr(depth ≥ z)].

The mean geometric channel fraction in a layer [z₁,z₂] is the integral of C(z) over that thickness, divided by z₂−z₁. The implementation uses 400 midpoint samples per layer; tests compare against finer integration. Constant circular cross sections, vertical channels and no elastic closure are simplifying assumptions. Actual channels may taper, angle, deform or close rapidly.

## Evidence classification of presets

| Parameter | Classification | Provenance / interpretation |
|---|---|---|
| A20 reference: 14 pins, 105–128 Hz; nominal midpoint 117 Hz | Primary regulatory parameter | [FDA K230420](source_docs/fda-k230420-dr-pen-microneedling-system.pdf), single-speed cleared configuration. Retail six-speed A20 revision conflict unresolved; not a gear table |
| Exceed reference: 6 pins, 100–150 Hz; midpoint 125 Hz | Primary regulatory parameter | [FDA K180778](source_docs/fda-k180778-exceed-facial-wrinkles.pdf). Does not characterize every newer Exceed variant |
| M8S 18 pins / M8 and A6S 16 pins | Manufacturer/seller configuration claim | [M8S brand page](https://drpen.com/products/dr-pen/m8s-2), [M8](https://drpen.com/products/dr-pen/m8), [A6S](https://drpen.com/products/dr-pen/a6s). Verify actual cartridge |
| M8S six gears | Unknown frequency map | Gears are recorded but deliberately do not change Hz automatically. Manual Hz default 120 is illustrative, not calibrated |
| M8S 9,000–16,000 RPM | Seller claim and conditional conversion | [Dealer page](https://drpen.us.com/product/dr-pen-m8s/). RPM÷60 assumes one stamp per revolution; 150–267 Hz is a hypothesis, not loaded measurement |
| Default hand speed 2 cm/s, width 8 mm, overlap 20%, two sweeps, duty 70% | Illustrative technique assumptions | No optimal or safe setting asserted |
| Default selected/reference area 400/500 cm² and region areas | Illustrative drawing assumptions | Not published patient measurements; edit for the actual analysis |
| Effective channel diameter 100 µm, penetration and dispersion 100% | Unknown; sensitivity assumptions | Not measured for Dr. Pen, not equated with shaft diameter |
| Actual/nominal ratio 0.5–1.3 | Illustrative uncertainty scenario | No calibration or statistical confidence interval; deeper-than-dial penetration is possible in published histology |
| SC 0.02 mm; total epidermis 0.10 mm; papillary dermis 0.25 mm; reticular dermis 1.20 mm | Illustrative anatomy | Broad conceptual layers only; variable by site/person. Region selection changes area, not assumed anatomical thickness |

No fitting to clinical outcomes was performed. Device presets supply count/rate references only; they do not prescribe depth, hand motion, contact duration or passes.

## Why nominal depth is not measured penetration

A small human histology/TEWL pilot sampled skin from one facelift patient. Its mechanical device showed approximately 0.6 mm channels at a 0.5 mm setting and 2.0 mm at a 1.5 mm setting. The ten-subject TEWL component also showed variable barrier recovery. This is evidence against assuming a universally exact or always shallower dial-to-tissue relationship, not a Dr. Pen calibration. The article contains a frequency/count arithmetic inconsistency, so its reported stroke setting should not be used to construct an M8S gear map. [[1]](https://pmc.ncbi.nlm.nih.gov/articles/PMC7671250/)

A separate histology report found closer setting/penetration correspondence through 1 mm and more inconsistency at 1.5–2.5 mm. Its sampled site and system cannot supply universal facial-depth corrections. [[2]](https://pubmed.ncbi.nlm.nih.gov/27530764/)

## Interpreting sensitivity

- In fixed-time mode, increasing hand speed changes equivalent sweeps and along-track pitch, but leaves event count unchanged. In fixed-pass mode, faster translation reduces contact time and attempts.
- More pins and Hz increase modeled event density, but do not independently determine penetration. Cartridge geometry, pressure, angle, skin stiffness and loaded motor performance are omitted.
- At positive depth, increasing nominal depth extends the depth curve without changing the constant-diameter surface footprint. A real depth-dependent channel diameter could change that relationship.
- Diameter affects channel area quadratically. The missing diameter measurement can dominate a visually precise coverage percentage.
- More attempts increase the random-site footprint with diminishing returns. This mathematical saturation is not a clinical benefit plateau or recommended treatment endpoint.

## Validation and practical use

The [model source](coverage-model.js) is separate from UI code. [Deterministic tests](data/coverage-model-tests.cjs) cover units, zero inputs, pass/time identity, monotonicity, high-count saturation, layer bounds, integration convergence, rate-preset provenance and broad finite-output scenarios. The test command is `node 10_microneedling_collagen_induction/data/coverage-model-tests.cjs`.

Use this lab to teach how assumptions change exposure, review a parameter record, or identify needed bench measurements. Exported JSON records the model assumptions, device name, recorded gear and rate provenance. For the clinical workflow and endpoint, use the [operator guide](index.html#doc7) and exact current IFU.

## Source-derived arithmetic check from Setterfield, printed p.58

The book's linear 10-needle,1cm module at120Hz yields **240 attempts/cm²** at5cm/s in one ideal sweep, and **1,200** at1cm/s. The [lab's textbook example button](coverage_depth_visualizer.html#book-example) reproduces these counts, and tests check both identities. These are kinematic examples, not measured loaded penetration, M8S parameters or therapeutic thresholds. [[6]](source_docs/setterfield_2026-10-14/setterfield-third-medical-edition-user-supplied.pdf#page=74)

This supports the speed/count units already used here. It provides no effective-channel-diameter measurement, spatial independence proof or cytokine calibration. The book's p.152 interval diagram therefore remains a schematic discussion in the [book analysis](index.html#doc13), with no biological “sweet spot” added to the model.

## Sources

1. Sasaki, human histology and TEWL pilot. https://pmc.ncbi.nlm.nih.gov/articles/PMC7671250/ — [unaltered open full-text XML](source_docs/clinician_2026-10-14/PMC7671250.xml); license and capture details in the manifest.
2. Sasaki, 2017 histology report. https://pubmed.ncbi.nlm.nih.gov/27530764/ — abstract inspected; not a universal depth calibration.
3. FDA K230420. [A20 regulatory summary](source_docs/fda-k230420-dr-pen-microneedling-system.pdf).
4. FDA K180778. [Exceed regulatory summary](source_docs/fda-k180778-exceed-facial-wrinkles.pdf).
5. DrPen.us.com M8S listing. https://drpen.us.com/product/dr-pen-m8s/ — unvalidated seller RPM claim.

6. Setterfield, third medical edition, printed p.58 (PDF74). [Supplied source](source_docs/setterfield_2026-10-14/setterfield-third-medical-edition-user-supplied.pdf#page=74) — B01; arithmetic benchmark only.

[Interactive lab](coverage_depth_visualizer.html) · [Sourcing](index.html#doc8) · [Saline and glide](index.html#doc11)

[Needle size, depth and density diagram](needle_density_diagram.html): paired skin cutaway and puncture map, with [methods](index.html#doc17); illustrative mechanical geometry.
